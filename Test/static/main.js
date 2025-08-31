// CollabStudy - Interactive JavaScript Functions



document.addEventListener('DOMContentLoaded', function() {
    // Mobile menu functionality
    const mobileMenuButton = document.getElementById('menu-btn');
    const mobileMenu = document.getElementById('mobile-menu');

    if (mobileMenuButton && mobileMenu) {
        mobileMenuButton.addEventListener('click', function() {
            mobileMenu.classList.toggle('hidden');
        });
    }

    // Smooth scrolling for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            const targetId = this.getAttribute('href');
            if(targetId === '#') return;
            const targetElement = document.querySelector(targetId);
            if(targetElement) {
                e.preventDefault();
                targetElement.scrollIntoView({
                    behavior: 'smooth'
                });
                // Close mobile menu if open
                if (mobileMenu && mobileMenu.classList && !mobileMenu.classList.contains('hidden')) {
                    mobileMenu.classList.add('hidden');
                }
            }
        });
    });

    // Sign Up Button Functionality
    const signUpButtons = document.querySelectorAll('a[href="#"], .bg-white.text-indigo-700');
    if (signUpButtons.length > 0) {
        signUpButtons.forEach(button => {
            button.addEventListener('click', function(e) {
                e.preventDefault();
                showSignUpModal();
            });
        });
    }

    // Get Started Button
    const getStartedButtons = document.querySelectorAll('.bg-white.text-indigo-700.px-6.py-3');
    if (getStartedButtons.length > 0) {
        getStartedButtons.forEach(button => {
            button.addEventListener('click', function(e) {
                e.preventDefault();
                showSignUpModal();
            });
        });
    }

    // Learn More Button
    const learnMoreButtons = document.querySelectorAll('.border-2.border-white.text-white.px-6.py-3');
    if (learnMoreButtons.length > 0) {
        learnMoreButtons.forEach(button => {
            button.addEventListener('click', function(e) {
                e.preventDefault();
                const howItWorksSection = document.getElementById('how-it-works');
                if (howItWorksSection) {
                    howItWorksSection.scrollIntoView({ behavior: 'smooth' });
                }
            });
        });
    }

    // Chat functionality
    const chatInput = document.querySelector('input[placeholder="Type your message..."]');
    const chatButtonElement = document.querySelector('.fa-paper-plane');
    const chatButton = chatButtonElement ? chatButtonElement.parentElement : null;
    const chatContainer = document.querySelector('.h-64.overflow-y-auto');

    if (chatInput && chatButton && chatContainer) {
        chatButton.addEventListener('click', sendMessage);
        chatInput.addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                sendMessage();
            }
        });
    }

    // Feature card interactions
    const featureCards = document.querySelectorAll('.feature-card');
    if (featureCards.length > 0) {
        featureCards.forEach(card => {
            card.addEventListener('click', function() {
                const featureName = this.querySelector('h3').textContent;
                showFeatureDetails(featureName);
            });
        });
    }

    // Technology stack interactions
    const techCards = document.querySelectorAll('.bg-white.rounded-lg.shadow-md.p-6');
    if (techCards.length > 0) {
        techCards.forEach(techCard => {
            techCard.addEventListener('click', function() {
                const techName = this.querySelector('span').textContent;
                showTechInfo(techName);
            });
        });
    }

    // Social media links
    const socialLinks = document.querySelectorAll('.w-10.h-10.rounded-full.bg-gray-800');
    if (socialLinks.length > 0) {
        socialLinks.forEach(socialLink => {
            socialLink.addEventListener('click', function(e) {
                e.preventDefault();
                const platform = this.querySelector('i').className;
                handleSocialMediaClick(platform);
            });
        });
    }

    // Footer links
    const footerLinks = document.querySelectorAll('footer a');
    if (footerLinks.length > 0) {
        footerLinks.forEach(link => {
            link.addEventListener('click', function(e) {
                e.preventDefault();
                const linkText = this.textContent;
                handleFooterLinkClick(linkText);
            });
        });
    }
});

// Function to send chat message
function sendMessage() {
    const chatInput = document.querySelector('input[placeholder="Type your message..."]');
    const chatContainer = document.querySelector('.h-64.overflow-y-auto');
    
    if (chatInput.value.trim() === '') return;

    const messageDiv = document.createElement('div');
    messageDiv.className = 'flex mb-4 items-start flex-row-reverse';
    messageDiv.innerHTML = `
        <div class="w-8 h-8 rounded-full bg-purple-200 ml-3 flex-shrink-0"></div>
        <div class="flex-1">
            <div class="font-semibold text-sm mb-1 text-right">You</div>
            <div class="bg-indigo-100 px-4 py-2 rounded-lg text-sm text-right">
                ${chatInput.value}
            </div>
        </div>
    `;

    chatContainer.appendChild(messageDiv);
    chatContainer.scrollTop = chatContainer.scrollHeight;
    chatInput.value = '';

    // Simulate AI response after 1 second
    setTimeout(() => {
        const aiResponse = generateAIResponse(chatInput.value);
        const aiDiv = document.createElement('div');
        aiDiv.className = 'flex mb-4 items-start';
        aiDiv.innerHTML = `
            <div class="w-8 h-8 rounded-full bg-indigo-200 mr-3 flex-shrink-0"></div>
            <div class="flex-1">
                <div class="font-semibold text-sm mb-1">AI Assistant</div>
                <div class="chat-bubble px-4 py-2 text-sm">
                    ${aiResponse}
                </div>
            </div>
        `;
        chatContainer.appendChild(aiDiv);
        chatContainer.scrollTop = chatContainer.scrollHeight;
    }, 1000);
}

// Generate AI response based on message
function generateAIResponse(message) {
    const responses = [
        "That's a great question! Let me help you with that.",
        "I can see you're working on this topic. Here's what I found...",
        "Based on your question, I recommend checking out these resources...",
        "That's an interesting point! Have you considered...",
        "I'm here to help! Let me break this down for you..."
    ];
    return responses[Math.floor(Math.random() * responses.length)];
}

// Show sign up modal
function showSignUpModal() {
    // Remove any existing modal first
    const existingModal = document.querySelector('.fixed.inset-0.bg-black.bg-opacity-50');
    if (existingModal) {
        existingModal.remove();
    }
    
    const modal = document.createElement('div');
    modal.className = 'fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50';
    modal.innerHTML = `
        <div class="bg-white rounded-lg p-8 max-w-md w-full mx-4">
            <div class="flex justify-between items-center mb-6">
                <h2 class="text-2xl font-bold text-gray-800">Join CollabStudy</h2>
                <button class="text-gray-500 hover:text-gray-700 text-2xl" onclick="this.closest('.fixed').remove()">&times;</button>
            </div>
            
            <!-- Step 1: Basic Information -->
            <div id="step-1" class="signup-step">
                <form id="signup-form" class="space-y-4">
                    <div>
                        <label class="block text-sm font-medium text-gray-700 mb-1">Username</label>
                        <input type="text" id="username" required class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-indigo-500" oninput="console.log('Username input:', this.value)">
                    </div>
                    <div>
                        <label class="block text-sm font-medium text-gray-700 mb-1">Full Name</label>
                        <input type="text" id="full_name" required class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-indigo-500" oninput="console.log('Full name input:', this.value)">
                    </div>
                    <div>
                        <label class="block text-sm font-medium text-gray-700 mb-1">Email</label>
                        <input type="email" id="email" required class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-indigo-500" oninput="console.log('Email input:', this.value)">
                    </div>
                    <div>
                        <label class="block text-sm font-medium text-gray-700 mb-1">Password</label>
                        <input type="password" id="password" required class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-indigo-500" oninput="console.log('Password input:', this.value ? '***' : 'empty')">
                    </div>
                    <div>
                        <label class="block text-sm font-medium text-gray-700 mb-1">Confirm Password</label>
                        <input type="password" id="confirm_password" required class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-indigo-500" oninput="console.log('Confirm password input:', this.value ? '***' : 'empty')">
                    </div>
                    <button type="button" onclick="validateStep1()" class="w-full bg-indigo-600 text-white py-2 px-4 rounded-md hover:bg-indigo-700 transition">
                        Next: Preferences
                    </button>
                </form>
            </div>

            <!-- Step 2: Grade Level -->
            <div id="step-2" class="signup-step hidden">
                <h3 class="text-lg font-semibold text-gray-800 mb-4">What's your grade level?</h3>
                <div class="space-y-4">
                    <!-- Elementary -->
                    <div>
                        <h4 class="font-medium text-gray-700 mb-2">Elementary</h4>
                        <div class="grid grid-cols-2 md:grid-cols-3 gap-2">
                            <label class="flex items-center space-x-2 cursor-pointer">
                                <input type="radio" name="grade_level" value="Elementary Grade 1" class="text-indigo-600">
                                <span>Grade 1</span>
                            </label>
                            <label class="flex items-center space-x-2 cursor-pointer">
                                <input type="radio" name="grade_level" value="Elementary Grade 2" class="text-indigo-600">
                                <span>Grade 2</span>
                            </label>
                            <label class="flex items-center space-x-2 cursor-pointer">
                                <input type="radio" name="grade_level" value="Elementary Grade 3" class="text-indigo-600">
                                <span>Grade 3</span>
                            </label>
                            <label class="flex items-center space-x-2 cursor-pointer">
                                <input type="radio" name="grade_level" value="Elementary Grade 4" class="text-indigo-600">
                                <span>Grade 4</span>
                            </label>
                            <label class="flex items-center space-x-2 cursor-pointer">
                                <input type="radio" name="grade_level" value="Elementary Grade 5" class="text-indigo-600">
                                <span>Grade 5</span>
                            </label>
                            <label class="flex items-center space-x-2 cursor-pointer">
                                <input type="radio" name="grade_level" value="Elementary Grade 6" class="text-indigo-600">
                                <span>Grade 6</span>
                            </label>
                        </div>
                    </div>

                    <!-- High School -->
                    <div>
                        <h4 class="font-medium text-gray-700 mb-2">High School</h4>
                        <div class="grid grid-cols-2 md:grid-cols-4 gap-2">
                            <label class="flex items-center space-x-2 cursor-pointer">
                                <input type="radio" name="grade_level" value="High School Grade 7" class="text-indigo-600">
                                <span>Grade 7</span>
                            </label>
                            <label class="flex items-center space-x-2 cursor-pointer">
                                <input type="radio" name="grade_level" value="High School Grade 8" class="text-indigo-600">
                                <span>Grade 8</span>
                            </label>
                            <label class="flex items-center space-x-2 cursor-pointer">
                                <input type="radio" name="grade_level" value="High School Grade 9" class="text-indigo-600">
                                <span>Grade 9</span>
                            </label>
                            <label class="flex items-center space-x-2 cursor-pointer">
                                <input type="radio" name="grade_level" value="High School Grade 10" class="text-indigo-600">
                                <span>Grade 10</span>
                            </label>
                        </div>
                    </div>

                    <!-- Senior High School -->
                    <div>
                        <h4 class="font-medium text-gray-700 mb-2">Senior High School</h4>
                        <div class="grid grid-cols-2 gap-2">
                            <label class="flex items-center space-x-2 cursor-pointer">
                                <input type="radio" name="grade_level" value="Senior High School Grade 11" class="text-indigo-600">
                                <span>Grade 11</span>
                            </label>
                            <label class="flex items-center space-x-2 cursor-pointer">
                                <input type="radio" name="grade_level" value="Senior High School Grade 12" class="text-indigo-600">
                                <span>Grade 12</span>
                            </label>
                        </div>
                    </div>

                    <!-- College -->
                    <div>
                        <h4 class="font-medium text-gray-700 mb-2">College</h4>
                        <div class="grid grid-cols-2 md:grid-cols-5 gap-2">
                            <label class="flex items-center space-x-2 cursor-pointer">
                                <input type="radio" name="grade_level" value="College 1st Year" class="text-indigo-600">
                                <span>1st Year</span>
                            </label>
                            <label class="flex items-center space-x-2 cursor-pointer">
                                <input type="radio" name="grade_level" value="College 2nd Year" class="text-indigo-600">
                                <span>2nd Year</span>
                            </label>
                            <label class="flex items-center space-x-2 cursor-pointer">
                                <input type="radio" name="grade_level" value="College 3rd Year" class="text-indigo-600">
                                <span>3rd Year</span>
                            </label>
                            <label class="flex items-center space-x-2 cursor-pointer">
                                <input type="radio" name="grade_level" value="College 4th Year" class="text-indigo-600">
                                <span>4th Year</span>
                            </label>
                            <label class="flex items-center space-x-2 cursor-pointer">
                                <input type="radio" name="grade_level" value="College 5th Year" class="text-indigo-600">
                                <span>5th Year</span>
                            </label>
                        </div>
                    </div>

                    <!-- Grad School -->
                    <div>
                        <h4 class="font-medium text-gray-700 mb-2">Graduate School</h4>
                        <div class="grid grid-cols-1 gap-2">
                            <label class="flex items-center space-x-2 cursor-pointer">
                                <input type="radio" name="grade_level" value="Grad School" class="text-indigo-600">
                                <span>Graduate School</span>
                            </label>
                        </div>
                    </div>
                </div>
                <div class="flex justify-between mt-6">
                    <button type="button" onclick="showStep(1)" class="bg-gray-500 text-white py-2 px-4 rounded-md hover:bg-gray-600 transition">
                        Back
                    </button>
                    <button type="button" onclick="validateStep2()" class="bg-indigo-600 text-white py-2 px-4 rounded-md hover:bg-indigo-700 transition">
                        Next: Personality
                    </button>
                </div>
            </div>

            <!-- Step 3: Personality Type -->
            <div id="step-3" class="signup-step hidden">
                <h3 class="text-lg font-semibold text-gray-800 mb-4">What's your personality type?</h3>
                <div class="space-y-3">
                    <label class="flex items-center space-x-3 cursor-pointer">
                        <input type="radio" name="personality_type" value="Extrovert" class="text-indigo-600">
                        <span>Extrovert - I enjoy group discussions and social learning</span>
                    </label>
                    <label class="flex items-center space-x-3 cursor-pointer">
                        <input type="radio" name="personality_type" value="Introvert" class="text-indigo-600">
                        <span>Introvert - I prefer quiet study sessions and one-on-one discussions</span>
                    </label>
                    <label class="flex items-center space-x-3 cursor-pointer">
                        <input type="radio" name="personality_type" value="Analytical" class="text-indigo-600">
                        <span>Analytical - I like detailed problem-solving and logical approaches</span>
                    </label>
                    <label class="flex items-center space-x-3 cursor-pointer">
                        <input type="radio" name="personality_type" value="Creative" class="text-indigo-600">
                        <span>Creative - I enjoy brainstorming and innovative thinking</span>
                    </label>
                </div>
                <div class="flex justify-between mt-6">
                    <button type="button" onclick="showStep(2)" class="bg-gray-500 text-white py-2 px-4 rounded-md hover:bg-gray-600 transition">
                        Back
                    </button>
                    <button type="button" onclick="validateStep3()" class="bg-indigo-600 text-white py-2 px-4 rounded-md hover:bg-indigo-700 transition">
                        Next: Learning Style
                    </button>
                </div>
            </div>

            <!-- Step 4: Learning Style -->
            <div id="step-4" class="signup-step hidden">
                <h3 class="text-lg font-semibold text-gray-800 mb-4">What's your preferred learning style?</h3>
                <div class="space-y-3">
                    <label class="flex items-center space-x-3 cursor-pointer">
                        <input type="radio" name="learning_style" value="Visual" class="text-indigo-600">
                        <span>Visual - I learn best through diagrams, charts, and visual aids</span>
                    </label>
                    <label class="flex items-center space-x-3 cursor-pointer">
                        <input type="radio" name="learning_style" value="Auditory" class="text-indigo-600">
                        <span>Auditory - I learn best through listening and discussions</span>
                    </label>
                    <label class="flex items-center space-x-3 cursor-pointer">
                        <input type="radio" name="learning_style" value="Kinesthetic" class="text-indigo-600">
                        <span>Kinesthetic - I learn best through hands-on activities and practice</span>
                    </label>
                    <label class="flex items-center space-x-3 cursor-pointer">
                        <input type="radio" name="learning_style" value="Reading/Writing" class="text-indigo-600">
                        <span>Reading/Writing - I learn best through text and note-taking</span>
                    </label>
                </div>
                <div class="flex justify-between mt-6">
                    <button type="button" onclick="showStep(3)" class="bg-gray-500 text-white py-2 px-4 rounded-md hover:bg-gray-600 transition">
                        Back
                    </button>
                    <button type="button" onclick="validateStep4()" class="bg-indigo-600 text-white py-2 px-4 rounded-md hover:bg-indigo-700 transition">
                        Next: Subjects
                    </button>
                </div>
            </div>

            <!-- Step 5: Subject Preferences -->
            <div id="step-5" class="signup-step hidden">
                <h3 class="text-lg font-semibold text-gray-800 mb-4">Which subjects are you most interested in studying?</h3>
                <p class="text-sm text-gray-600 mb-4">Select all that apply:</p>
                <div class="space-y-2">
                    <label class="flex items-center space-x-3 cursor-pointer">
                        <input type="checkbox" name="preferred_subjects" value="Mathematics" class="text-indigo-600">
                        <span>Mathematics</span>
                    </label>
                    <label class="flex items-center space-x-3 cursor-pointer">
                        <input type="checkbox" name="preferred_subjects" value="Physics" class="text-indigo-600">
                        <span>Physics</span>
                    </label>
                    <label class="flex items-center space-x-3 cursor-pointer">
                        <input type="checkbox" name="preferred_subjects" value="Chemistry" class="text-indigo-600">
                        <span>Chemistry</span>
                    </label>
                    <label class="flex items-center space-x-3 cursor-pointer">
                        <input type="checkbox" name="preferred_subjects" value="Biology" class="text-indigo-600">
                        <span>Biology</span>
                    </label>
                    <label class="flex items-center space-x-3 cursor-pointer">
                        <input type="checkbox" name="preferred_subjects" value="Computer Science" class="text-indigo-600">
                        <span>Computer Science</span>
                    </label>
                    <label class="flex items-center space-x-3 cursor-pointer">
                        <input type="checkbox" name="preferred_subjects" value="English Literature" class="text-indigo-600">
                        <span>English Literature</span>
                    </label>
                    <label class="flex items-center space-x-3 cursor-pointer">
                        <input type="checkbox" name="preferred_subjects" value="History" class="text-indigo-600">
                        <span>History</span>
                    </label>
                    <label class="flex items-center space-x-3 cursor-pointer">
                        <input type="checkbox" name="preferred_subjects" value="Economics" class="text-indigo-600">
                        <span>Economics</span>
                    </label>
                    <label class="flex items-center space-x-3 cursor-pointer">
                        <input type="checkbox" name="preferred_subjects" value="Psychology" class="text-indigo-600">
                        <span>Psychology</span>
                    </label>
                    <label class="flex items-center space-x-3 cursor-pointer">
                        <input type="checkbox" name="preferred_subjects" value="Art" class="text-indigo-600">
                        <span>Art</span>
                    </label>
                </div>
                <div class="flex justify-between mt-6">
                    <button type="button" onclick="showStep(4)" class="bg-gray-500 text-white py-2 px-4 rounded-md hover:bg-gray-600 transition">
                        Back
                    </button>
                    <button type="button" onclick="validateStep5()" class="bg-indigo-600 text-white py-2 px-4 rounded-md hover:bg-indigo-700 transition">
                        Next: Study Times
                    </button>
                </div>
            </div>

            <!-- Step 6: Available Study Times -->
            <div id="step-6" class="signup-step hidden">
                <h3 class="text-lg font-semibold text-gray-800 mb-4">When are you available for group study sessions?</h3>
                <p class="text-sm text-gray-600 mb-4">Select all that apply:</p>
                <div class="space-y-2">
                    <label class="flex items-center space-x-3 cursor-pointer">
                        <input type="checkbox" name="available_times" value="Weekday Morning" class="text-indigo-600">
                        <span>Weekday Morning (6 AM - 12 PM)</span>
                    </label>
                    <label class="flex items-center space-x-3 cursor-pointer">
                        <input type="checkbox" name="available_times" value="Weekday Afternoon" class="text-indigo-600">
                        <span>Weekday Afternoon (12 PM - 6 PM)</span>
                    </label>
                    <label class="flex items-center space-x-3 cursor-pointer">
                        <input type="checkbox" name="available_times" value="Weekday Evening" class="text-indigo-600">
                        <span>Weekday Evening (6 PM - 10 PM)</span>
                    </label>
                    <label class="flex items-center space-x-3 cursor-pointer">
                        <input type="checkbox" name="available_times" value="Weekday Night" class="text-indigo-600">
                        <span>Weekday Night (10 PM - 12 AM)</span>
                    </label>
                    <label class="flex items-center space-x-3 cursor-pointer">
                        <input type="checkbox" name="available_times" value="Weekend Morning" class="text-indigo-600">
                        <span>Weekend Morning (6 AM - 12 PM)</span>
                    </label>
                    <label class="flex items-center space-x-3 cursor-pointer">
                        <input type="checkbox" name="available_times" value="Weekend Afternoon" class="text-indigo-600">
                        <span>Weekend Afternoon (12 PM - 6 PM)</span>
                    </label>
                    <label class="flex items-center space-x-3 cursor-pointer">
                        <input type="checkbox" name="available_times" value="Weekend Evening" class="text-indigo-600">
                        <span>Weekend Evening (6 PM - 10 PM)</span>
                    </label>
                    <label class="flex items-center space-x-3 cursor-pointer">
                        <input type="checkbox" name="available_times" value="Weekend Night" class="text-indigo-600">
                        <span>Weekend Night (10 PM - 12 AM)</span>
                    </label>
                </div>
                <div class="flex justify-between mt-6">
                    <button type="button" onclick="showStep(5)" class="bg-gray-500 text-white py-2 px-4 rounded-md hover:bg-gray-600 transition">
                        Back
                    </button>
                    <button type="button" onclick="completeSignup()" class="bg-green-600 text-white py-2 px-4 rounded-md hover:bg-green-700 transition">
                        Create Account
                    </button>
                </div>
            </div>
        </div>
    `;

    document.body.appendChild(modal);
    
    // Store signup data globally
    window.signupData = {};
    
    // Wait a moment for the modal to be fully rendered
    setTimeout(() => {
        // Debug: Check if form elements are created
        console.log('Modal created, checking form elements:');
        console.log('Username element:', document.getElementById('username'));
        console.log('Full name element:', document.getElementById('full_name'));
        console.log('Email element:', document.getElementById('email'));
        console.log('Password element:', document.getElementById('password'));
        console.log('Confirm password element:', document.getElementById('confirm_password'));
    }, 100);
}

// Function to show specific step
function showStep(stepNumber) {
    // Hide all steps
    document.querySelectorAll('.signup-step').forEach(step => {
        step.classList.add('hidden');
    });
    
    // Show the specified step
    document.getElementById(`step-${stepNumber}`).classList.remove('hidden');
}

// Validate step 1 (basic information)
function validateStep1() {
    console.log('validateStep1 called');
    
    const usernameElement = document.getElementById('username');
    const fullNameElement = document.getElementById('full_name');
    const emailElement = document.getElementById('email');
    const passwordElement = document.getElementById('password');
    const confirmPasswordElement = document.getElementById('confirm_password');
    
    console.log('Form elements found:', {
        username: !!usernameElement,
        fullName: !!fullNameElement,
        email: !!emailElement,
        password: !!passwordElement,
        confirmPassword: !!confirmPasswordElement
    });
    
    // Check if elements exist
    if (!usernameElement || !fullNameElement || !emailElement || !passwordElement || !confirmPasswordElement) {
        console.error('Form elements not found');
        showErrorMessage('Form error. Please refresh and try again.');
        return;
    }
    
    const username = usernameElement.value.trim();
    const fullName = fullNameElement.value.trim();
    const email = emailElement.value.trim();
    const password = passwordElement.value;
    const confirmPassword = confirmPasswordElement.value;
    
    console.log('Form values:', {
        username: username,
        fullName: fullName,
        email: email,
        password: password ? '***' : 'empty',
        confirmPassword: confirmPassword ? '***' : 'empty'
    });
    
    if (!username || !fullName || !email || !password || !confirmPassword) {
        console.log('Validation failed - empty fields detected');
        showErrorMessage('Please fill in all fields');
        return;
    }
    
    if (password !== confirmPassword) {
        showErrorMessage('Passwords do not match');
        return;
    }
    
    if (password.length < 6) {
        showErrorMessage('Password must be at least 6 characters long');
        return;
    }
    
    // Store data and move to next step
    window.signupData = {
        username: username,
        full_name: fullName,
        email: email,
        password: password
    };
    
    showStep(2);
}

// Validate step 2 (grade level)
function validateStep2() {
    const gradeLevel = document.querySelector('input[name="grade_level"]:checked');
    
    if (!gradeLevel) {
        showErrorMessage('Please select your grade level');
        return;
    }
    
    window.signupData.grade_level = gradeLevel.value;
    showStep(3);
}

// Validate step 3 (personality type)
function validateStep3() {
    const personalityType = document.querySelector('input[name="personality_type"]:checked');
    
    if (!personalityType) {
        showErrorMessage('Please select your personality type');
        return;
    }
    
    window.signupData.personality_type = personalityType.value;
    showStep(4);
}

// Validate step 4 (learning style)
function validateStep4() {
    const learningStyle = document.querySelector('input[name="learning_style"]:checked');
    
    if (!learningStyle) {
        showErrorMessage('Please select your learning style');
        return;
    }
    
    window.signupData.learning_style = learningStyle.value;
    showStep(5);
}

// Validate step 5 (subject preferences)
function validateStep5() {
    const selectedSubjects = document.querySelectorAll('input[name="preferred_subjects"]:checked');
    
    if (selectedSubjects.length === 0) {
        showErrorMessage('Please select at least one subject');
        return;
    }
    
    window.signupData.preferred_subjects = Array.from(selectedSubjects).map(subject => subject.value);
    showStep(6);
}

// Complete signup process
function completeSignup() {
    const selectedTimes = document.querySelectorAll('input[name="available_times"]:checked');
    
    if (selectedTimes.length === 0) {
        showErrorMessage('Please select at least one available time');
        return;
    }
    
    window.signupData.available_times = Array.from(selectedTimes).map(time => time.value);
    
    // Send registration request to backend
    fetch('/api/register', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify(window.signupData)
    })
    .then(response => response.json())
    .then(data => {
        if (data.error) {
            showErrorMessage(data.error);
        } else {
            showSuccessMessage('Account created successfully! Welcome to CollabStudy!');
            // Store user info in localStorage
            localStorage.setItem('userName', window.signupData.username);
            localStorage.setItem('userEmail', window.signupData.email);
            localStorage.setItem('fullName', window.signupData.full_name);
            // Close modal and redirect to dashboard immediately
            document.querySelector('.fixed.inset-0').remove();
            console.log('Registration successful, redirecting to dashboard...');
            window.location.href = '/dashboard';
        }
    })
    .catch(error => {
        showErrorMessage('Registration failed. Please try again.');
        console.error('Error:', error);
    });
}

// Show feature details modal
function showFeatureDetails(featureName) {
    const featureInfo = {
        'Intelligent Group Matching': 'Our AI algorithm analyzes your academic profile, study habits, and schedule to find the perfect study partners. It considers factors like subject expertise, availability, and learning style preferences.',
        'Real-Time Collaboration': 'Experience seamless real-time communication with video calls, screen sharing, collaborative whiteboards, and instant file sharing. Work together as if you were in the same room.',
        'Secure Authentication': 'Enterprise-grade security with end-to-end encryption, two-factor authentication, and secure data storage. Your privacy and academic information are protected.',
        'Flexible Group Management': 'Create public or private study groups, set topics and schedules, manage member permissions, and organize study sessions with ease.',
        'AI-Powered Suggestions': 'Get personalized study recommendations, resource suggestions, and learning path guidance based on your group discussions and progress.',
        'Progress Tracking': 'Monitor your learning journey with detailed analytics, study session logs, achievement badges, and performance insights.'
    };

    const modal = document.createElement('div');
    modal.className = 'fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50';
    modal.innerHTML = `
        <div class="bg-white rounded-lg p-8 max-w-2xl w-full mx-4">
            <div class="flex justify-between items-center mb-6">
                <h2 class="text-2xl font-bold text-gray-800">${featureName}</h2>
                <button class="text-gray-500 hover:text-gray-700 text-2xl" onclick="this.closest('.fixed').remove()">&times;</button>
            </div>
            <p class="text-gray-600 text-lg leading-relaxed">${featureInfo[featureName] || 'Feature details coming soon!'}</p>
            <div class="mt-6 flex justify-end">
                <button onclick="this.closest('.fixed').remove()" class="bg-indigo-600 text-white px-6 py-2 rounded-md hover:bg-indigo-700 transition">
                    Got it!
                </button>
            </div>
        </div>
    `;

    document.body.appendChild(modal);
}

// Show technology information
function showTechInfo(techName) {
    const techDetails = {
        'Python': 'Backend server logic, AI algorithms, and data processing',
        'Flask': 'Web framework for building the API and server endpoints',
        'HTML5': 'Modern semantic markup for accessible web content',
        'CSS3': 'Advanced styling with animations and responsive design',
        'JavaScript': 'Interactive frontend functionality and real-time updates',
        'SQLite': 'Lightweight database for user data and study group management'
    };

    const modal = document.createElement('div');
    modal.className = 'fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50';
    modal.innerHTML = `
        <div class="bg-white rounded-lg p-8 max-w-lg w-full mx-4">
            <div class="flex justify-between items-center mb-6">
                <h2 class="text-2xl font-bold text-gray-800">${techName}</h2>
                <button class="text-gray-500 hover:text-gray-700 text-2xl" onclick="this.closest('.fixed').remove()">&times;</button>
            </div>
            <p class="text-gray-600 text-lg leading-relaxed">${techDetails[techName] || 'Technology information coming soon!'}</p>
            <div class="mt-6 flex justify-end">
                <button onclick="this.closest('.fixed').remove()" class="bg-indigo-600 text-white px-6 py-2 rounded-md hover:bg-indigo-700 transition">
                    Close
                </button>
            </div>
        </div>
    `;

    document.body.appendChild(modal);
}

// Handle social media clicks
function handleSocialMediaClick(platform) {
    const platforms = {
        'fab fa-facebook-f': 'Facebook',
        'fab fa-twitter': 'Twitter',
        'fab fa-instagram': 'Instagram',
        'fab fa-youtube': 'YouTube'
    };
    
    const platformName = platforms[platform] || 'Social Media';
    showSuccessMessage(`Redirecting to ${platformName}... (Demo mode)`);
}

// Handle footer link clicks
function handleFooterLinkClick(linkText) {
    const linkActions = {
        'Group Matching': 'Navigate to group matching feature',
        'Real-Time Chat': 'Open chat interface',
        'Resource Sharing': 'Show resource library',
        'Progress Tracking': 'Display progress dashboard',
        'Documentation': 'Open documentation',
        'API Reference': 'Show API documentation',
        'Tutorials': 'Display tutorial videos',
        'Blog': 'Open blog section'
    };
    
    const action = linkActions[linkText] || 'Navigate to ' + linkText;
    showSuccessMessage(`${action} (Demo mode)`);
}

// Show success message
function showSuccessMessage(message) {
    const notification = document.createElement('div');
    notification.className = 'fixed top-4 right-4 bg-green-500 text-white px-6 py-3 rounded-lg shadow-lg z-50 transform transition-all duration-300';
    notification.textContent = message;
    
    document.body.appendChild(notification);
    
    // Animate in
    setTimeout(() => {
        notification.style.transform = 'translateX(0)';
    }, 100);
    
    // Remove after 3 seconds
    setTimeout(() => {
        notification.style.transform = 'translateX(100%)';
        setTimeout(() => {
            notification.remove();
        }, 300);
    }, 3000);
}

// Show error message
function showErrorMessage(message) {
    const notification = document.createElement('div');
    notification.className = 'fixed top-4 right-4 bg-red-500 text-white px-6 py-3 rounded-lg shadow-lg z-50 transform transition-all duration-300';
    notification.textContent = message;
    
    document.body.appendChild(notification);
    
    // Animate in
    setTimeout(() => {
        notification.style.transform = 'translateX(0)';
    }, 100);
    
    // Remove after 3 seconds
    setTimeout(() => {
        notification.style.transform = 'translateX(100%)';
        setTimeout(() => {
            notification.remove();
        }, 300);
    }, 3000);
}

// Add loading states to buttons
document.addEventListener('click', function(e) {
    if (e.target.tagName === 'BUTTON' || e.target.closest('button') || e.target.closest('a')) {
        const button = e.target.tagName === 'BUTTON' ? e.target : e.target.closest('button') || e.target.closest('a');
        if (button && !button.classList.contains('loading')) {
            button.classList.add('loading');
            button.style.opacity = '0.7';
            button.style.pointerEvents = 'none';
            
            setTimeout(() => {
                button.classList.remove('loading');
                button.style.opacity = '';
                button.style.pointerEvents = '';
            }, 1000);
        }
    }
});

// Add hover effects to interactive elements
document.addEventListener('DOMContentLoaded', function() {
    // Add cursor pointer to clickable elements
    document.querySelectorAll('button, a, .feature-card, .bg-white.rounded-lg').forEach(element => {
        element.style.cursor = 'pointer';
    });
});

// Show login modal
function showLoginModal() {
    const modal = document.getElementById('login-modal');
    if (modal) {
        modal.classList.remove('hidden');
    }

    // Handle login form submission
    const loginForm = document.getElementById('login-form');
    if (loginForm) {
        // Remove any existing event listeners to prevent duplicates
        const newForm = loginForm.cloneNode(true);
        loginForm.parentNode.replaceChild(newForm, loginForm);
        
        newForm.addEventListener('submit', function(e) {
            e.preventDefault();
            
            const emailField = document.getElementById('login-email');
            const passwordField = document.getElementById('login-password');
            
            const loginData = {
                email: emailField ? emailField.value : '',
                password: passwordField ? passwordField.value : ''
            };

            // Send login request to backend
            fetch('/api/login', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(loginData)
            })
            .then(response => {
                return response.json();
            })
            .then(data => {
                if (data.error) {
                    showErrorMessage(data.error);
                } else {
                    showSuccessMessage('Login successful! Welcome back!');
                    
                    // Store user info in localStorage
                    localStorage.setItem('userName', data.user.username || data.user.email);
                    localStorage.setItem('userEmail', data.user.email);
                    localStorage.setItem('fullName', data.user.full_name || data.user.username);
                    
                    // Close modal and redirect to dashboard
                    closeLoginModal();
                    window.location.href = '/dashboard';
                }
            })
            .catch(error => {
                console.error('Login fetch error:', error);
                showErrorMessage('Login failed. Please try again.');
            });
        });
    } else {
        console.error('Login form not found!');
    }
}

// Close login modal
function closeLoginModal() {
    const modal = document.getElementById('login-modal');
    if (modal) {
        modal.classList.add('hidden');
    }
}

// Show error message
function showErrorMessage(message) {
    const notification = document.createElement('div');
    notification.className = 'fixed top-4 right-4 bg-red-500 text-white px-6 py-3 rounded-lg shadow-lg z-50 transform transition-all duration-300';
    notification.textContent = message;
    
    document.body.appendChild(notification);
    
    // Animate in
    setTimeout(() => {
        notification.style.transform = 'translateX(0)';
    }, 100);
    
    // Remove after 3 seconds
    setTimeout(() => {
        notification.style.transform = 'translateX(100%)';
        setTimeout(() => {
            notification.remove();
        }, 300);
    }, 3000);
}

// Update UI after successful login
function updateUIAfterLogin(user) {
    // Update navigation to show user info
    const navLinks = document.getElementById('nav-links');
    if (navLinks) {
        navLinks.innerHTML = `
            <a href="#features" class="hover:text-gray-200 transition">Features</a>
            <a href="#how-it-works" class="hover:text-gray-200 transition">How It Works</a>
            <span class="text-white">Welcome, ${user.full_name}!</span>
            <button onclick="logout()" class="bg-red-600 text-white px-4 py-2 rounded-lg font-medium hover:bg-red-700 transition">Logout</button>
        `;
    }
    
    // Update mobile menu
    const mobileMenu = document.getElementById('mobile-menu');
    if (mobileMenu) {
        mobileMenu.innerHTML = `
            <a href="#features" class="hover:text-gray-200 transition">Features</a>
            <a href="#how-it-works" class="hover:text-gray-200 transition">How It Works</a>
            <span class="text-white">Welcome, ${user.full_name}!</span>
            <button onclick="logout()" class="bg-red-600 text-white px-4 py-2 rounded-lg font-medium hover:bg-red-700 transition">Logout</button>
        `;
    }
}

// Logout function
function logout() {
    fetch('/api/logout')
        .then(response => response.json())
        .then(data => {
            showSuccessMessage('Logged out successfully');
            // Reset UI to logged-out state
            location.reload();
        })
        .catch(error => {
            console.error('Logout error:', error);
            location.reload();
        });
}

// Make functions globally accessible
window.showLoginModal = showLoginModal;
window.showSignUpModal = showSignUpModal;
window.showErrorMessage = showErrorMessage;
window.showSuccessMessage = showSuccessMessage;
window.closeLoginModal = closeLoginModal;
window.showStep = showStep;
window.validateStep1 = validateStep1;
window.validateStep2 = validateStep2;
window.validateStep3 = validateStep3;
window.validateStep4 = validateStep4;
window.validateStep5 = validateStep5;
window.completeSignup = completeSignup;