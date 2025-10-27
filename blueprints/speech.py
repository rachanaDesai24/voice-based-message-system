from flask import Blueprint, request, jsonify, current_app, send_file
from flask_login import login_required, current_user
from utils.auth import login_or_token_required
from werkzeug.utils import secure_filename
import speech_recognition as sr
import pyttsx3
import os
import tempfile
import uuid
from datetime import datetime
import wave
import io

speech_bp = Blueprint('speech', __name__)

# Initialize speech recognition
recognizer = sr.Recognizer()

# Supported audio formats
ALLOWED_EXTENSIONS = {'wav', 'mp3', 'flac', 'm4a', 'ogg'}

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def get_audio_duration(file_path):
    """Get duration of audio file in seconds"""
    try:
        with wave.open(file_path, 'r') as wav_file:
            frames = wav_file.getnframes()
            rate = wav_file.getframerate()
            duration = frames / float(rate)
            return duration
    except:
        return None

@speech_bp.route('/recognize', methods=['POST'])
@login_or_token_required
def recognize_speech():
    """Convert audio to text using speech recognition"""
    try:
        # Check if file is present
        if 'audio' not in request.files:
            return jsonify({
                'error': {
                    'code': 'NO_AUDIO_FILE',
                    'message': 'No audio file provided',
                    'suggestions': ['Upload an audio file in WAV, MP3, FLAC, M4A, or OGG format']
                }
            }), 400
        
        file = request.files['audio']
        
        if file.filename == '':
            return jsonify({
                'error': {
                    'code': 'EMPTY_FILENAME',
                    'message': 'No file selected',
                    'suggestions': ['Select an audio file to upload']
                }
            }), 400
        
        if not allowed_file(file.filename):
            return jsonify({
                'error': {
                    'code': 'INVALID_FILE_FORMAT',
                    'message': 'Unsupported audio format',
                    'suggestions': ['Use WAV, MP3, FLAC, M4A, or OGG format']
                }
            }), 400
        
        # Save uploaded file temporarily
        filename = secure_filename(file.filename)
        temp_dir = tempfile.gettempdir()
        temp_path = os.path.join(temp_dir, f"{uuid.uuid4()}_{filename}")
        file.save(temp_path)
        
        try:
            # Get audio duration
            duration = get_audio_duration(temp_path)
            
            # Check file size (limit to 10MB)
            file_size = os.path.getsize(temp_path)
            if file_size > 10 * 1024 * 1024:  # 10MB
                return jsonify({
                    'error': {
                        'code': 'FILE_TOO_LARGE',
                        'message': 'Audio file is too large (max 10MB)',
                        'suggestions': ['Use a shorter audio recording or compress the file']
                    }
                }), 400
            
            # Perform speech recognition
            with sr.AudioFile(temp_path) as source:
                # Adjust for ambient noise
                recognizer.adjust_for_ambient_noise(source, duration=0.5)
                audio = recognizer.record(source)
            
            # Try multiple recognition engines
            recognition_results = []
            
            # Google Speech Recognition (free tier)
            try:
                text = recognizer.recognize_google(audio)
                recognition_results.append({
                    'engine': 'google',
                    'text': text,
                    'confidence': 0.9  # Google doesn't provide confidence scores
                })
            except sr.UnknownValueError:
                pass
            except sr.RequestError as e:
                current_app.logger.warning(f"Google Speech Recognition error: {e}")
            
            # Sphinx (offline recognition)
            try:
                text = recognizer.recognize_sphinx(audio)
                recognition_results.append({
                    'engine': 'sphinx',
                    'text': text,
                    'confidence': 0.7  # Sphinx typically has lower accuracy
                })
            except sr.UnknownValueError:
                pass
            except sr.RequestError as e:
                current_app.logger.warning(f"Sphinx Speech Recognition error: {e}")
            
            if not recognition_results:
                return jsonify({
                    'error': {
                        'code': 'RECOGNITION_FAILED',
                        'message': 'Could not understand the audio',
                        'suggestions': [
                            'Speak more clearly',
                            'Reduce background noise',
                            'Try recording again'
                        ]
                    }
                }), 422
            
            # Return the best result (prefer Google over Sphinx)
            best_result = recognition_results[0]
            
            return jsonify({
                'text': best_result['text'],
                'confidence': best_result['confidence'],
                'engine': best_result['engine'],
                'duration': duration,
                'file_size': file_size,
                'alternatives': recognition_results[1:] if len(recognition_results) > 1 else []
            }), 200
            
        finally:
            # Clean up temporary file
            if os.path.exists(temp_path):
                os.remove(temp_path)
                
    except Exception as e:
        current_app.logger.error(f"Speech recognition error: {e}")
        return jsonify({
            'error': {
                'code': 'RECOGNITION_ERROR',
                'message': 'Speech recognition failed due to server error',
                'suggestions': ['Please try again with a different audio file']
            }
        }), 500

@speech_bp.route('/synthesize', methods=['POST'])
@login_or_token_required
def synthesize_speech():
    """Convert text to audio using text-to-speech"""
    try:
        try:
            data = request.get_json()
        except Exception as json_error:
            return jsonify({
                'error': {
                    'code': 'INVALID_REQUEST',
                    'message': 'Request must contain valid JSON data',
                    'suggestions': ['Ensure Content-Type is application/json and body contains valid JSON']
                }
            }), 400
        
        if data is None:
            return jsonify({
                'error': {
                    'code': 'INVALID_REQUEST',
                    'message': 'Request must contain JSON data',
                    'suggestions': ['Ensure Content-Type is application/json']
                }
            }), 400
        
        text = data.get('text', '').strip()
        
        if not text:
            return jsonify({
                'error': {
                    'code': 'NO_TEXT',
                    'message': 'No text provided for synthesis',
                    'suggestions': ['Provide text to convert to speech']
                }
            }), 400
        
        if len(text) > 5000:  # Limit text length
            return jsonify({
                'error': {
                    'code': 'TEXT_TOO_LONG',
                    'message': 'Text is too long (max 5000 characters)',
                    'suggestions': ['Use shorter text for synthesis']
                }
            }), 400
        
        # Get user preferences for voice settings
        voice_speed = current_user.get_preference('voice_speed', 1.0)
        voice_volume = current_user.get_preference('voice_volume', 1.0)
        
        # Initialize TTS engine
        engine = pyttsx3.init()
        
        # Set voice properties
        voices = engine.getProperty('voices')
        if voices:
            # Prefer female voice for accessibility
            for voice in voices:
                if 'female' in voice.name.lower() or 'woman' in voice.name.lower():
                    engine.setProperty('voice', voice.id)
                    break
        
        # Set rate and volume
        rate = engine.getProperty('rate')
        engine.setProperty('rate', int(rate * voice_speed))
        engine.setProperty('volume', min(1.0, voice_volume))
        
        # Generate unique filename
        filename = f"tts_{uuid.uuid4()}.wav"
        temp_dir = tempfile.gettempdir()
        output_path = os.path.join(temp_dir, filename)
        
        # Save to file
        engine.save_to_file(text, output_path)
        engine.runAndWait()
        
        # Check if file was created
        if not os.path.exists(output_path):
            return jsonify({
                'error': {
                    'code': 'SYNTHESIS_FAILED',
                    'message': 'Failed to generate audio file',
                    'suggestions': ['Try with different text or check system audio settings']
                }
            }), 500
        
        # Get file info
        file_size = os.path.getsize(output_path)
        duration = get_audio_duration(output_path)
        
        # Return file info (in a real app, you might store this and return a URL)
        return jsonify({
            'message': 'Text-to-speech synthesis successful',
            'text': text,
            'file_size': file_size,
            'duration': duration,
            'voice_settings': {
                'speed': voice_speed,
                'volume': voice_volume
            },
            'download_url': f'/api/speech/download/{filename}'
        }), 200
        
    except Exception as e:
        current_app.logger.error(f"Text-to-speech error: {e}")
        return jsonify({
            'error': {
                'code': 'SYNTHESIS_ERROR',
                'message': 'Text-to-speech synthesis failed due to server error',
                'suggestions': ['Please try again with different text']
            }
        }), 500

@speech_bp.route('/download/<filename>', methods=['GET'])
@login_or_token_required
def download_audio(filename):
    """Download generated audio file"""
    try:
        # Validate filename
        if not filename or '..' in filename or '/' in filename:
            return jsonify({
                'error': {
                    'code': 'INVALID_FILENAME',
                    'message': 'Invalid filename',
                    'suggestions': ['Use a valid filename']
                }
            }), 400
        
        temp_dir = tempfile.gettempdir()
        file_path = os.path.join(temp_dir, filename)
        
        if not os.path.exists(file_path):
            return jsonify({
                'error': {
                    'code': 'FILE_NOT_FOUND',
                    'message': 'Audio file not found',
                    'suggestions': ['The file may have expired or been deleted']
                }
            }), 404
        
        return send_file(
            file_path,
            as_attachment=True,
            download_name=filename,
            mimetype='audio/wav'
        )
        
    except Exception as e:
        current_app.logger.error(f"Audio download error: {e}")
        return jsonify({
            'error': {
                'code': 'DOWNLOAD_ERROR',
                'message': 'Failed to download audio file',
                'suggestions': ['Please try generating the audio again']
            }
        }), 500

@speech_bp.route('/test', methods=['GET'])
@login_or_token_required
def test_speech_services():
    """Test speech services availability"""
    try:
        services_status = {
            'speech_recognition': {
                'available': True,
                'engines': []
            },
            'text_to_speech': {
                'available': False,
                'voices': []
            }
        }
        
        # Test speech recognition engines
        try:
            # Test if we can create a recognizer
            test_recognizer = sr.Recognizer()
            services_status['speech_recognition']['engines'].append('google')
            services_status['speech_recognition']['engines'].append('sphinx')
        except Exception as e:
            services_status['speech_recognition']['available'] = False
            services_status['speech_recognition']['error'] = str(e)
        
        # Test text-to-speech
        try:
            test_engine = pyttsx3.init()
            voices = test_engine.getProperty('voices')
            services_status['text_to_speech']['available'] = True
            
            if voices:
                for voice in voices[:3]:  # Limit to first 3 voices
                    services_status['text_to_speech']['voices'].append({
                        'id': voice.id,
                        'name': voice.name,
                        'gender': 'female' if 'female' in voice.name.lower() else 'male'
                    })
        except Exception as e:
            services_status['text_to_speech']['error'] = str(e)
        
        return jsonify({
            'status': 'Speech services test completed',
            'services': services_status
        }), 200
        
    except Exception as e:
        return jsonify({
            'error': {
                'code': 'TEST_FAILED',
                'message': 'Failed to test speech services',
                'details': str(e)
            }
        }), 500