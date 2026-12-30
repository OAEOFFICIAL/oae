// Quiz Mobile Menu Toggle
        const quizHamburger = document.getElementById('quizHamburger');
        const quizMobileMenu = document.getElementById('quizMobileMenu');
        
        if (quizHamburger) quizHamburger.addEventListener('click', function() {
            quizMobileMenu.classList.toggle('active');
            
            // Change hamburger icon
            const icon = this.querySelector('i');
            if (quizMobileMenu.classList.contains('active')) {
                icon.classList.remove('fa-bars');
                icon.classList.add('fa-times');
            } else {
                icon.classList.remove('fa-times');
                icon.classList.add('fa-bars');
            }
        });
        
        // Toggle mobile dropdowns
        document.querySelectorAll('.quiz-mobile-toggle').forEach(toggle => {
            toggle.addEventListener('click', function(e) {
                e.preventDefault();
                const dropdown = this.nextElementSibling;
                const icon = this.querySelector('.fa-chevron-down');
                
                // Close other dropdowns
                document.querySelectorAll('.quiz-mobile-dropdown').forEach(other => {
                    if (other !== dropdown) {
                        other.classList.remove('active');
                        other.previousElementSibling.querySelector('.fa-chevron-down').style.transform = 'rotate(0deg)';
                    }
                });
                
                dropdown.classList.toggle('active');
                
                if (dropdown.classList.contains('active')) {
                    icon.style.transform = 'rotate(180deg)';
                } else {
                    icon.style.transform = 'rotate(0deg)';
                }
            });
        });
        
        // Quiz Search Functionality
        const quizSearchBtn = document.querySelector('.quiz-search-btn');
        const quizSearchInput = document.querySelector('.quiz-search-container input');
        
        // Send a search to the right quiz, or to the quiz home page
        function searchQuizzes(text) {
            const words = text.trim().toLowerCase();
            const exam = ['jamb', 'waec', 'post-utme'].find(name => words.includes(name));
            const subject = Object.keys(navbarSubjectNameMap).find(name => words.includes(name));
            if (subject) window.location.href = `/quizzes/practice/?subject=${navbarSubjectNameMap[subject]}`;
            else if (exam) window.location.href = `/quizzes/${exam}/`;
            else window.location.href = '/quizzes/';
        }

        if (quizSearchBtn) quizSearchBtn.addEventListener('click', function() {
            if (quizSearchInput.value.trim()) {
                searchQuizzes(quizSearchInput.value);
            } else {
                quizSearchInput.focus();
            }
        });
        
        if (quizSearchInput) quizSearchInput.addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                if (this.value.trim()) {
                    searchQuizzes(this.value);
                }
            }
        });
        
        // Join/Dashboard Button - Check Auth State
        const quizJoinBtn = document.getElementById('quizJoinBtn');
        const quizJoinMobile = document.getElementById('quizJoinMobile');
        const userDataStr = localStorage.getItem('oae_user');
        
        function updateQuizJoinUI() {
            if (userDataStr) {
                if (quizJoinBtn) {
                    quizJoinBtn.textContent = 'Dashboard';
                    quizJoinBtn.style.background = '#059669';
                }
                if (quizJoinMobile) {
                    quizJoinMobile.innerHTML = '<i class="fas fa-tachometer-alt"></i> Dashboard';
                    quizJoinMobile.style.background = '#059669';
                }
            }
        }
        updateQuizJoinUI();
        
        if (quizJoinBtn) {
            quizJoinBtn.addEventListener('click', function() {
                if (!userDataStr) {
                    window.location.href = '/signup/';
                } else {
                    window.location.href = '/dashboard.html';
                }
            });
        }
        
        if (quizJoinMobile) {
            quizJoinMobile.addEventListener('click', function() {
                if (!userDataStr) {
                    window.location.href = '/signup/';
                } else {
                    window.location.href = '/dashboard.html';
                }
            });
        }
        
        // Demo dashboard link
        const quizDemo = document.getElementById('quizDemo');
        if (quizDemo) quizDemo.addEventListener('click', function(e) {
            e.preventDefault();
            window.location.href = '/dashboard.html';
        });
        
        // Close mobile menu when clicking outside
        document.addEventListener('click', function(event) {
            if (!event.target.closest('.quiz-navbar') && quizMobileMenu && quizMobileMenu.classList.contains('active')) {
                quizMobileMenu.classList.remove('active');
                quizHamburger.querySelector('i').classList.remove('fa-times');
                quizHamburger.querySelector('i').classList.add('fa-bars');
                
                // Close all dropdowns
                document.querySelectorAll('.quiz-mobile-dropdown').forEach(dropdown => {
                    dropdown.classList.remove('active');
                });
                
                // Reset all icons
                document.querySelectorAll('.quiz-mobile-toggle .fa-chevron-down').forEach(icon => {
                    icon.style.transform = 'rotate(0deg)';
                });
            }
        });

        // Dynamically fix subject and exam links to absolute quiz.htm paths with appropriate params
        const navbarSubjectNameMap = {
            'mathematics': 'mathematics',
            'maths': 'mathematics',
            'english language': 'english',
            'english': 'english',
            'biology': 'biology',
            'chemistry': 'chemistry',
            'physics': 'physics',
            'government': 'government',
            'literature': 'literature',
            'economics': 'economics',
            'crs': 'crs',
            'irs': 'crs',
            'crs / irs': 'crs',
            'geography': 'geography',
            'french': 'french',
            'agriculture': 'agriculture',
            'home economics': 'home-economics',
            'commerce': 'commerce',
            'accounting': 'accounting'
        };

        const navbarExamNameMap = {
            'jamb cbt practice': 'jamb',
            'jamb cbt': 'jamb',
            'jamb': 'jamb',
            'waec practice': 'waec',
            'waec': 'waec',
            'neco practice': 'neco',
            'neco': 'neco',
            'gce practice': 'gce',
            'gce': 'gce',
            'post-utme practice': 'post-utme',
            'post-utme': 'post-utme',
            'mock exams': 'jamb',
            'nabteb': 'nabteb',
            'semester exams': 'jamb'
        };

        document.querySelectorAll('.quiz-navbar a, .quiz-mobile-menu a').forEach(link => {
            if (link.classList.contains('quiz-mobile-toggle')) return;
            const href = link.getAttribute('href');
            const isPlaceholder = href === '#' || href === '' || !href || href.includes('Exam/') || href.includes('/quizzes/post-utme/');
            if (isPlaceholder) {
                const text = link.textContent.trim().toLowerCase();
                
                // Match exam first
                let matched = false;
                for (const [key, value] of Object.entries(navbarExamNameMap)) {
                    if (text === key || text.includes(key)) {
                        link.href = ['waec', 'neco', 'gce', 'nabteb'].includes(value) ? `/quizzes/papers/?exam=${value}` : `/quizzes/practice/?exam=${value}`;
                        matched = true;
                        break;
                    }
                }
                
                if (!matched) {
                    for (const [key, value] of Object.entries(navbarSubjectNameMap)) {
                        if (text === key || text.includes(key)) {
                            link.href = `/quizzes/practice/?subject=${value}`;
                            break;
                        }
                    }
                }
            }
        });