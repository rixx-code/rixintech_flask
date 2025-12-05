/**
 * RixInTech - Main JavaScript File
 * Handles interactivity and dynamic behavior
 */

// ============================================================================
// Smooth Scrolling for Navigation Links
// ============================================================================

document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});

// ============================================================================
// Button Click Handlers
// ============================================================================

document.querySelectorAll('.btn').forEach(button => {
    button.addEventListener('click', function() {
        const buttonText = this.textContent.trim();
        
        if (buttonText.includes('Watch First Video')) {
            alert('Video player coming soon! Record your first video and add it here.');
        } else if (buttonText.includes('Learn Strategy')) {
            // Scroll to strategy section
            document.getElementById('strategy').scrollIntoView({ behavior: 'smooth' });
        } else if (buttonText.includes('Get Started')) {
            alert('Ready to start? Check out the production guide!');
        }
    });
});

// ============================================================================
// Navbar Scroll Effect
// ============================================================================

let lastScrollTop = 0;
const navbar = document.querySelector('.navbar');

window.addEventListener('scroll', function() {
    let scrollTop = window.pageYOffset || document.documentElement.scrollTop;
    
    if (scrollTop > 100) {
        navbar.style.boxShadow = '0 2px 10px rgba(0, 0, 0, 0.3)';
    } else {
        navbar.style.boxShadow = 'none';
    }
    
    lastScrollTop = scrollTop <= 0 ? 0 : scrollTop;
});

// ============================================================================
// Intersection Observer for Fade-in Animation
// ============================================================================

const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -50px 0px'
};

const observer = new IntersectionObserver(function(entries) {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.style.opacity = '1';
            entry.target.style.transform = 'translateY(0)';
        }
    });
}, observerOptions);

// Observe all cards and sections
document.querySelectorAll('.card, section').forEach(element => {
    element.style.opacity = '0';
    element.style.transform = 'translateY(20px)';
    element.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
    observer.observe(element);
});

// ============================================================================
// API Calls (Optional - for future enhancements)
// ============================================================================

/**
 * Fetch strategy data from API
 */
async function fetchStrategy() {
    try {
        const response = await fetch('/api/strategy');
        const data = await response.json();
        console.log('Strategy data:', data);
        return data;
    } catch (error) {
        console.error('Error fetching strategy:', error);
    }
}

/**
 * Fetch platforms data from API
 */
async function fetchPlatforms() {
    try {
        const response = await fetch('/api/platforms');
        const data = await response.json();
        console.log('Platforms data:', data);
        return data;
    } catch (error) {
        console.error('Error fetching platforms:', error);
    }
}

/**
 * Fetch posting times from API
 */
async function fetchPostingTimes() {
    try {
        const response = await fetch('/api/posting-times');
        const data = await response.json();
        console.log('Posting times:', data);
        return data;
    } catch (error) {
        console.error('Error fetching posting times:', error);
    }
}

// ============================================================================
// Utility Functions
// ============================================================================

/**
 * Log current time in IST
 */
function getCurrentTimeIST() {
    const now = new Date();
    const istTime = new Date(now.toLocaleString('en-US', { timeZone: 'Asia/Kolkata' }));
    console.log('Current IST time:', istTime.toLocaleTimeString());
    return istTime;
}

/**
 * Check if current time is within posting window
 */
function isOptimalPostingTime() {
    const now = new Date();
    const istTime = new Date(now.toLocaleString('en-US', { timeZone: 'Asia/Kolkata' }));
    const hours = istTime.getHours();
    const minutes = istTime.getMinutes();
    
    // East Coast: 6:30 PM - 10:30 PM IST
    const eastCoastStart = 18.5; // 6:30 PM
    const eastCoastEnd = 22.5;   // 10:30 PM
    
    // West Coast: 10:30 PM - 2:30 AM IST
    const westCoastStart = 22.5; // 10:30 PM
    const westCoastEnd = 2.5;    // 2:30 AM (next day)
    
    const currentTime = hours + (minutes / 60);
    
    const isEastCoast = currentTime >= eastCoastStart && currentTime <= eastCoastEnd;
    const isWestCoast = currentTime >= westCoastStart || currentTime <= westCoastEnd;
    
    return isEastCoast || isWestCoast;
}

// ============================================================================
// Initialize
// ============================================================================

document.addEventListener('DOMContentLoaded', function() {
    console.log('RixInTech website loaded!');
    console.log('Current time:', getCurrentTimeIST());
    console.log('Optimal posting time?', isOptimalPostingTime());
    
    // Uncomment to fetch data on page load
    // fetchStrategy();
    // fetchPlatforms();
    // fetchPostingTimes();
});
