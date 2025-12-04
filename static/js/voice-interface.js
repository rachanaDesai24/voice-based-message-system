// Complete Voice-Only System for Blind Users
// No typing required - everything by voice

class VoiceInterface {
    constructor() {
        this.recognition = null;
        this.synthesis = null;
        this.isListening = false;
        this.isRecording = false;
        this.voiceActivated = false;

        this.init();
    }

    init() {
        this.initSpeechRecognition();
        this.initSpeechSynthesis();
        this.setupGlobalCommands();
    }

    initSpeechRecognition() {
        const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;

        if (SpeechRecognition) {
            this.recognition = new SpeechRecognition();
            this.recognition.continuous = false;
            this.recognition.interimResults = false;
            this.recognition.lang = 'en-US';

            this.recognition.onstart = () => {
                this.isListening = true;
                console.log('Listening...');
            };

            this.recognition.onend = () => {
                this.isListening = false;
            };

            this.recognition.onerror = (event) => {
                console.error('Recognition error:', event.error);
                this.isListening = false;
            };
        }
    }

    initSpeechSynthesis() {
        if ('speechSynthesis' in window) {
            this.synthesis = window.speechSynthesis;
        }
    }

    setupGlobalCommands() {
        document.addEventListener('keydown', (e) => {
            if (e.ctrlKey && e.shiftKey && e.key === 'V') {
                e.preventDefault();
                this.startVoiceCommand();
            }
            if (e.ctrlKey && e.shiftKey && e.key === 'F') {
                e.preventDefault();
                this.startVoiceFormFilling();
            }
        });
    }

    speak(text) {
        if (!this.synthesis) return Promise.resolve();

        return new Promise((resolve) => {
            this.synthesis.cancel();
            const utterance = new SpeechSynthesisUtterance(text);
            utterance.rate = 0.9;
            utterance.volume = 1;
            utterance.onend = () => resolve();
            this.synthesis.speak(utterance);
        });
    }

    processEmailInput(text) {
        let email = text.toLowerCase();
        email = email.replace(/\s*at the rate\s*/gi, '@');
        email = email.replace(/\s+at\s+/gi, '@');
        email = email.replace(/\s+dot\s+/gi, '.');
        email = email.replace(/\s*@\s*/g, '@');
        email = email.replace(/\s*\.\s*/g, '.');
        email = email.replace(/\s+/g, '');
        return email;
    }

    processUsernameInput(text) {
        return text.toLowerCase().replace(/\s+/g, '');
    }

    async getVoiceInput(prompt, timeout = 10000) {
        if (!this.recognition) {
            alert('Voice not supported. Use Chrome or Edge browser.');
            return null;
        }

        if (prompt) {
            await this.speak(prompt);
        }

        return new Promise((resolve) => {
            this.recognition.onresult = (event) => {
                const text = event.results[0][0].transcript.trim();
                console.log('Heard:', text);
                resolve(text);
            };

            setTimeout(() => {
                try {
                    this.recognition.start();
                } catch (e) {
                    console.error(e);
                    resolve(null);
                }
            }, 500);

            setTimeout(() => {
                if (this.isListening) {
                    try { this.recognition.stop(); } catch (e) {}
                    resolve(null);
                }
            }, timeout);
        });
    }

    // Enhanced confirmation method - more flexible
    async getConfirmation(message) {
        await this.speak(message + '. Say yes to continue, or no to cancel');
        await this.sleep(1000);
        
        const response = await this.getVoiceInput('', 8000);
        console.log('Raw confirmation response:', response);
        
        if (!response) {
            console.log('No response received, asking again');
            await this.speak('No response heard. Please try again');
            return await this.getConfirmation(message);
        }
        
        const lower = response.toLowerCase();
        console.log('Confirmation response (lowercase):', lower);
        
        // Check for YES variations
        if (lower.includes('yes') || lower.includes('yeah') || lower.includes('yep') || 
            lower.includes('sure') || lower.includes('ok') || lower.includes('okay') ||
            lower.includes('confirm') || lower.includes('proceed') || lower.includes('continue')) {
            console.log('YES detected - returning true');
            await this.speak('Confirmed');
            await this.sleep(500);
            return true;
        }
        
        // Check for NO variations
        if (lower.includes('no') || lower.includes('nope') || lower.includes('cancel') || 
            lower.includes('stop') || lower.includes('abort')) {
            console.log('NO detected - returning false');
            await this.speak('Cancelled');
            await this.sleep(500);
            return false;
        }
        
        // If unclear, ask again
        console.log('Unclear response, asking again');
        await this.speak('I did not understand. Please say yes or no clearly');
        await this.sleep(1000);
        return await this.getConfirmation(message);
    }

    // Enhanced password input with character-by-character option
    async getPasswordByVoice() {
        await this.speak('Say your password. You can say it normally, or say spell to spell it character by character');
        await this.sleep(2000);
        
        const response = await this.getVoiceInput('', 8000);
        if (!response) return null;
        
        if (response.toLowerCase().includes('spell')) {
            await this.speak('Spelling mode. Say each character one by one. Say done when finished');
            let password = '';
            
            for (let i = 0; i < 20; i++) {
                await this.sleep(1000);
                const char = await this.getVoiceInput('Character ' + (i + 1), 5000);
                
                if (!char) continue;
                
                const lower = char.toLowerCase().trim();
                
                if (lower === 'done' || lower === 'finish' || lower === 'complete') {
                    break;
                }
                
                // Handle special characters
                if (lower === 'space') password += ' ';
                else if (lower === 'at' || lower === 'at sign') password += '@';
                else if (lower === 'dot' || lower === 'period') password += '.';
                else if (lower === 'underscore') password += '_';
                else if (lower === 'dash' || lower === 'hyphen') password += '-';
                else if (lower === 'exclamation' || lower === 'exclamation mark') password += '!';
                else if (lower === 'question' || lower === 'question mark') password += '?';
                else if (lower === 'hash' || lower === 'hashtag') password += '#';
                else if (lower === 'dollar' || lower === 'dollar sign') password += '$';
                else if (lower === 'percent') password += '%';
                else if (lower.match(/^(zero|one|two|three|four|five|six|seven|eight|nine)$/)) {
                    const nums = {zero:0,one:1,two:2,three:3,four:4,five:5,six:6,seven:7,eight:8,nine:9};
                    password += nums[lower];
                } else if (lower.match(/^\d$/)) {
                    password += lower;
                } else if (lower.length === 1) {
                    password += lower;
                } else {
                    password += char.charAt(0);
                }
                
                await this.speak('Added');
            }
            
            await this.speak(`Password has ${password.length} characters`);
            return password;
        } else {
            return response;
        }
    }

    // Enhanced email input with better formatting
    async getEmailByVoice() {
        await this.speak('Say your email address. For example: john at gmail dot com. Or say spell to spell it character by character');
        await this.sleep(2000);
        
        const response = await this.getVoiceInput('', 10000);
        if (!response) return null;
        
        if (response.toLowerCase().includes('spell')) {
            await this.speak('Spelling mode. Say each character one by one. Say done when finished');
            let email = '';
            
            for (let i = 0; i < 50; i++) {
                await this.sleep(1000);
                const char = await this.getVoiceInput('Character ' + (i + 1), 5000);
                
                if (!char) continue;
                
                const lower = char.toLowerCase().trim();
                
                if (lower === 'done' || lower === 'finish' || lower === 'complete') {
                    break;
                }
                
                if (lower === 'at' || lower === 'at sign' || lower === 'at the rate') email += '@';
                else if (lower === 'dot' || lower === 'period') email += '.';
                else if (lower === 'underscore') email += '_';
                else if (lower === 'dash' || lower === 'hyphen') email += '-';
                else if (lower.match(/^\d$/)) email += lower;
                else if (lower.length === 1) email += lower;
                else email += char.charAt(0);
                
                await this.speak('Added');
            }
            
            await this.speak(`Email is ${email}`);
            return email;
        } else {
            return this.processEmailInput(response);
        }
    }

    // Enhanced username input
    async getUsernameByVoice() {
        await this.speak('Say your username. Or say spell to spell it character by character');
        await this.sleep(2000);
        
        const response = await this.getVoiceInput('', 8000);
        if (!response) return null;
        
        if (response.toLowerCase().includes('spell')) {
            await this.speak('Spelling mode. Say each character one by one. Say done when finished');
            let username = '';
            
            for (let i = 0; i < 30; i++) {
                await this.sleep(1000);
                const char = await this.getVoiceInput('Character ' + (i + 1), 5000);
                
                if (!char) continue;
                
                const lower = char.toLowerCase().trim();
                
                if (lower === 'done' || lower === 'finish' || lower === 'complete') {
                    break;
                }
                
                if (lower === 'underscore') username += '_';
                else if (lower === 'dash' || lower === 'hyphen') username += '-';
                else if (lower.match(/^\d$/)) username += lower;
                else if (lower.length === 1) username += lower;
                else username += char.charAt(0);
                
                await this.speak('Added');
            }
            
            await this.speak(`Username is ${username}`);
            return username;
        } else {
            return this.processUsernameInput(response);
        }
    }

    async startVoiceCommand() {
        await this.speak('Listening for command. Say: login, register, compose, inbox, dashboard, or help');
        
        const command = await this.getVoiceInput('');
        if (!command) return;

        const cmd = command.toLowerCase();
        
        if (cmd.includes('login')) {
            await this.speak('Going to login');
            setTimeout(() => window.location.href = '/login', 1000);
        } else if (cmd.includes('register')) {
            await this.speak('Going to register');
            setTimeout(() => window.location.href = '/register', 1000);
        } else if (cmd.includes('compose')) {
            await this.speak('Going to compose');
            setTimeout(() => window.location.href = '/compose', 1000);
        } else if (cmd.includes('inbox')) {
            await this.speak('Going to inbox');
            setTimeout(() => window.location.href = '/inbox', 1000);
        } else if (cmd.includes('dashboard')) {
            await this.speak('Going to dashboard');
            setTimeout(() => window.location.href = '/dashboard', 1000);
        } else if (cmd.includes('help')) {
            await this.speak('Commands: login, register, compose, inbox, dashboard. Press Control Shift V for commands. Press Control Shift F to fill forms by voice');
        } else {
            await this.speak('Not recognized. Say help for commands');
        }
    }

    async startVoiceFormFilling() {
        const path = window.location.pathname;
        
        if (path === '/login') {
            await this.voiceLogin();
        } else if (path === '/register') {
            await this.voiceRegister();
        } else if (path === '/compose') {
            await this.voiceCompose();
        }
    }

    async voiceLogin() {
        await this.speak('Voice login. I will ask for username and password');
        await this.sleep(2000);
        
        const username = await this.getUsernameByVoice();
        if (!username) {
            await this.speak('Username not provided. Cancelling');
            return;
        }
        
        const usernameField = document.querySelector('input[name="username"]');
        if (usernameField) {
            usernameField.value = username;
            await this.speak(`Username set to: ${username}`);
        }
        
        await this.sleep(1500);
        
        const password = await this.getPasswordByVoice();
        if (!password) {
            await this.speak('Password not provided. Cancelling');
            return;
        }
        
        const passwordField = document.querySelector('input[name="password"]');
        if (passwordField) {
            passwordField.value = password;
            await this.speak('Password entered successfully');
        }
        
        await this.sleep(1500);
        
        const confirm = await this.getConfirmation('Ready to login');
        console.log('Login confirmation result:', confirm);
        
        if (confirm) {
            await this.speak('Logging in now');
            await this.sleep(500);
            
            // Find the submit button and click it
            const submitBtn = document.querySelector('#loginBtn') || 
                             document.querySelector('button[type="submit"]') ||
                             document.querySelector('.btn-primary');
            
            console.log('Login button found:', submitBtn);
            
            if (submitBtn) {
                // Click the button to trigger form submission
                submitBtn.click();
                console.log('Login button clicked');
            } else {
                await this.speak('Error: Could not find login button');
                console.error('Login button not found');
            }
        } else {
            await this.speak('Login cancelled');
        }
    }

    async voiceRegister() {
        await this.speak('Voice registration. I will ask for username, email, and password');
        await this.sleep(2000);
        
        const username = await this.getUsernameByVoice();
        if (!username) {
            await this.speak('Username not provided. Cancelling');
            return;
        }
        
        const usernameField = document.querySelector('input[name="username"]');
        if (usernameField) {
            usernameField.value = username;
            await this.speak(`Username set to: ${username}`);
        }
        
        await this.sleep(1500);
        
        const email = await this.getEmailByVoice();
        if (!email) {
            await this.speak('Email not provided. Cancelling');
            return;
        }
        
        const emailField = document.querySelector('input[name="email"]');
        if (emailField) {
            emailField.value = email;
            await this.speak(`Email set to: ${email}`);
        }
        
        await this.sleep(1500);
        
        const password = await this.getPasswordByVoice();
        if (!password) {
            await this.speak('Password not provided. Cancelling');
            return;
        }
        
        const passwordField = document.querySelector('input[name="password"]');
        const confirmField = document.querySelector('input[name="confirmPassword"]');
        if (passwordField) {
            passwordField.value = password;
            if (confirmField) confirmField.value = password;
            await this.speak('Password entered successfully');
        }
        
        await this.sleep(1500);
        
        const confirm = await this.getConfirmation('Ready to register');
        console.log('Register confirmation result:', confirm);
        
        if (confirm) {
            await this.speak('Registering your account now');
            await this.sleep(500);
            
            // Find the submit button and click it
            const submitBtn = document.querySelector('#registerBtn') || 
                             document.querySelector('button[type="submit"]') ||
                             document.querySelector('.btn-primary');
            
            console.log('Register button found:', submitBtn);
            
            if (submitBtn) {
                // Click the button to trigger form submission
                submitBtn.click();
                console.log('Register button clicked');
            } else {
                await this.speak('Error: Could not find register button');
                console.error('Register button not found');
            }
        } else {
            await this.speak('Registration cancelled');
        }
    }

    async voiceCompose() {
        await this.speak('Voice compose. I will ask for recipient, subject, and message');
        await this.sleep(2000);
        
        const recipient = await this.getEmailByVoice();
        if (!recipient) {
            await this.speak('Recipient not provided. Cancelling');
            return;
        }
        
        const recipientField = document.querySelector('input[name="recipient"]');
        if (recipientField) {
            recipientField.value = recipient;
            await this.speak(`Recipient set to: ${recipient}`);
        }
        
        await this.sleep(1500);
        
        const subject = await this.getVoiceInput('Say message subject', 10000);
        if (!subject) {
            await this.speak('Subject not provided. Cancelling');
            return;
        }
        
        const subjectField = document.querySelector('input[name="subject"]');
        if (subjectField) {
            subjectField.value = subject;
            await this.speak(`Subject set to: ${subject}`);
        }
        
        await this.sleep(1500);
        await this.speak('Say your complete message. You have 15 seconds');
        await this.sleep(1000);
        
        const content = await this.getVoiceInput('', 15000);
        if (!content) {
            await this.speak('Message not provided. Cancelling');
            return;
        }
        
        const contentField = document.querySelector('textarea[name="content"]');
        if (contentField) {
            contentField.value = content;
            await this.speak('Message entered successfully');
        }
        
        await this.sleep(1500);
        
        const confirm = await this.getConfirmation('Ready to send message');
        console.log('Compose confirmation result:', confirm);
        
        if (confirm) {
            await this.speak('Sending message now');
            await this.sleep(500);
            
            // Find the submit button and click it
            const submitBtn = document.querySelector('#sendBtn') || 
                             document.querySelector('button[type="submit"]') ||
                             document.querySelector('.btn-primary');
            
            console.log('Compose button found:', submitBtn);
            
            if (submitBtn) {
                // Click the button to trigger form submission
                submitBtn.click();
                console.log('Compose button clicked');
            } else {
                await this.speak('Error: Could not find send button');
                console.error('Send button not found');
            }
        } else {
            await this.speak('Message cancelled');
        }
    }

    sleep(ms) {
        return new Promise(resolve => setTimeout(resolve, ms));
    }

    announcePageLoad() {
        const path = window.location.pathname;
        let msg = '';

        if (path === '/') {
            msg = 'Welcome to Voice Messaging System. This is the home page. If you are a new user, press Control Shift V and say register to create an account. If you already have an account, press Control Shift V and say login to sign in. You can also press Control Shift V anytime for navigation commands';
        } else if (path === '/login') {
            msg = 'Login page. Press Control Shift F to login by voice. If you need to create an account, press Control Shift V and say register';
        } else if (path === '/register') {
            msg = 'Register page. Press Control Shift F to register by voice and create your new account';
        } else if (path === '/dashboard') {
            msg = 'Dashboard. Press Control Shift V for voice commands';
        } else if (path === '/compose') {
            msg = 'Compose page. Press Control Shift F to compose by voice';
        } else if (path === '/inbox') {
            msg = 'Inbox page. Press Control Shift V for commands';
        }

        if (msg && this.voiceActivated) {
            this.speak(msg);
        }
    }
}

// AUTO-START - No button needed, voice starts immediately
document.addEventListener('DOMContentLoaded', function () {
    window.voiceInterface = new VoiceInterface();
    
    // Auto-activate immediately after 1 second
    setTimeout(() => {
        window.voiceInterface.voiceActivated = true;
        window.voiceInterface.speak('Voice system activated. Welcome to Voice Messaging System for blind users. This is completely voice controlled. Press Control Shift V for navigation commands. Press Control Shift F to fill forms by voice. I will now describe this page');
        
        setTimeout(() => {
            window.voiceInterface.announcePageLoad();
        }, 8000);
    }, 1000);
});
