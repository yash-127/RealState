  
        document.addEventListener('DOMContentLoaded', () => {

            // --- Page Navigation ---
            const allPages = document.querySelectorAll('.page');
            const allNavLinks = document.querySelectorAll('.nav-link');

            function showPage(pageId) {
                // Hide all pages
                allPages.forEach(page => {
                    page.classList.remove('page-active');
                });
                
                // Show the target page
                const targetPage = document.getElementById(pageId);
                if (targetPage) {
                    targetPage.classList.add('page-active');
                    window.scrollTo(0, 0); // Scroll to top
                } else {
                    // Fallback to home if page not found
                    document.getElementById('home').classList.add('page-active');
                }
            }

          

            // --- Search Form ---
            const searchForm = document.getElementById('search-form');
            const locationInput = document.getElementById('location');
            const searchLocationSpan = document.getElementById('search-location');

          

            // --- Search Tabs ---
            const tabButtons = document.querySelectorAll('.tab-btn');
            tabButtons.forEach(btn => {
                btn.addEventListener('click', () => {
                    tabButtons.forEach(b => b.classList.remove('tab-active'));
                    btn.classList.add('tab-active');
                });
            });

            // --- Modal Handling ---
            const loginModal = document.getElementById('login-modal');
            const loginTriggers = document.querySelectorAll('.login-trigger');
            const signupModal = document.getElementById('signup-modal');
            const loginBtn = document.getElementById('login-btn');
            const signupBtn = document.getElementById('signup-btn');
            const switchToSignup = document.getElementById('switch-to-signup');
            const switchToLogin = document.getElementById('switch-to-login');
            const modalCloseBtns = document.querySelectorAll('.modal-close-btn');

            function showModal(modal) {
                modal.classList.add('show');
            }
            function hideModal(modal) {
                modal.classList.remove('show');
            }

            loginTriggers.forEach(trigger => {
    trigger.addEventListener('click', () => showModal(loginModal));
});
            signupBtn.addEventListener('click', () => showModal(signupModal));

            modalCloseBtns.forEach(btn => {
                btn.addEventListener('click', () => {
                    const modalId = btn.getAttribute('data-close');
                    hideModal(document.getElementById(modalId));
                });
            });

            switchToSignup.addEventListener('click', () => {
                hideModal(loginModal);
                showModal(signupModal);
            });
            
            switchToLogin.addEventListener('click', () => {
                hideModal(signupModal);
                showModal(loginModal);
            });
            
            // Close modal on overlay click
            [loginModal, signupModal].forEach(modal => {
                modal.addEventListener('click', (e) => {
                    if (e.target === modal) {
                        hideModal(modal);
                    }
                });
            });

            // --- Fake Auth Simulation ---
            const loginForm = document.getElementById('login-form');
            const signupForm = document.getElementById('signup-form');
            const logoutBtn = document.getElementById('logout-btn');
            const authButtons = document.getElementById('auth-buttons');
            const profileButton = document.getElementById('profile-button');

            function loginUser(e) {
                e.preventDefault();
                hideModal(loginModal);
                hideModal(signupModal);
                authButtons.classList.add('hidden');
                profileButton.classList.remove('hidden');
            }

            function logoutUser() {
                authButtons.classList.remove('hidden');
                profileButton.classList.add('hidden');
            }

            logoutBtn.addEventListener('click', logoutUser);

            // --- Property Page Gallery ---
               const mainImage = document.getElementById('main-property-image');
    const thumbnails = document.querySelectorAll('.property-thumbnails img');

    if (mainImage && thumbnails.length) {
        thumbnails.forEach(thumb => {
            thumb.addEventListener('click', () => {
                mainImage.src = thumb.src
                    .replace('200x125', '800x500')
                    .replace('View', 'Main');

                thumbnails.forEach(t => t.classList.remove('active'));
                thumb.classList.add('active');
            });
        });
    }




        });

document.querySelectorAll('.nav-links .nav-link').forEach(link => {
    link.addEventListener('click', function (e) {

        const target = this.getAttribute('href');  
        const home = "/"; // home URL

        // only scroll links with # (Buy / Contact Us / Agents)
        if (target.startsWith("#")) {

            // If NOT on home page
            if (window.location.pathname !== home) {
                e.preventDefault();
                window.location.href = home + target;  // redirect to home then scroll
            }

            // else → normal scroll happens
        }
    });
});

