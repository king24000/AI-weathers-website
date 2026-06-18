// Weather Flask App JavaScript

// Initialize all features on DOM ready
document.addEventListener('DOMContentLoaded', () => {
    // Bootstrap Tooltips
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(t => new bootstrap.Tooltip(t));

    // Common Initializations
    initNavbar();
    initFooterYear();
    initReveal();
    setupCityAutocomplete();
    updateWeatherIcons();
    initCounters();
    initForms();
    initCards();
    initAlerts();
    initTheme();
});

// Navigation scroll effect
function initNavbar() {
    const nav = document.getElementById('mainNav');
    if (!nav) return;
    window.addEventListener('scroll', () => {
        if (window.scrollY > 50) nav.classList.add('navbar-scrolled');
        else nav.classList.remove('navbar-scrolled');
    });
}

// Stats Counter Animation
function initCounters() {
    const counters = document.querySelectorAll('[data-count]');
    const duration = 2000;

    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const target = entry.target;
                const countTo = parseFloat(target.getAttribute('data-count'));
                const suffix = target.getAttribute('data-suffix') || '';
                const decimals = parseInt(target.getAttribute('data-decimals') || 0);
                
                let startTime = null;
                const animate = (currentTime) => {
                    if (!startTime) startTime = currentTime;
                    const progress = Math.min((currentTime - startTime) / duration, 1);
                    const currentCount = progress * countTo;
                    target.innerText = currentCount.toFixed(decimals) + suffix;
                    if (progress < 1) requestAnimationFrame(animate);
                    else target.innerText = countTo.toFixed(decimals) + suffix;
                };
                requestAnimationFrame(animate);
                observer.unobserve(target);
            }
        });
    }, { threshold: 0.05 });
    counters.forEach(c => observer.observe(c));
}

// Reveal animations on scroll
function initReveal() {
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('revealed');
                observer.unobserve(entry.target);
            }
        });
    }, { threshold: 0.1 });
    document.querySelectorAll('.animate-up').forEach(el => observer.observe(el));
}

// Weather icon mapping logic
function updateWeatherIcons() {
    const weatherIcons = {
        'clear': 'fas fa-sun weather-icon-sun',
        'clouds': 'fas fa-cloud weather-icon-cloud',
        'rain': 'fas fa-cloud-showers-heavy weather-icon-rain',
        'drizzle': 'fas fa-cloud-rain weather-icon-rain',
        'thunderstorm': 'fas fa-cloud-bolt weather-icon-bolt',
        'snow': 'fas fa-snowflake weather-icon-snow',
        'mist': 'fas fa-smog weather-icon-mist',
        'haze': 'fas fa-smog weather-icon-mist',
        'fog': 'fas fa-smog weather-icon-mist',
        'tornado': 'fas fa-tornado weather-icon-bolt',
        'squall': 'fas fa-wind weather-icon-mist'
    };

    document.querySelectorAll('[data-weather]').forEach(element => {
        const weather = element.dataset.weather.toLowerCase();
        const baseClass = weatherIcons[weather] || 'fas fa-cloud-sun weather-icon-cloud';
        
        const classesToRemove = Array.from(element.classList).filter(c => 
            c.startsWith('fa-') || c.startsWith('fas') || c.startsWith('weather-icon-')
        );
        classesToRemove.forEach(c => element.classList.remove(c));
        baseClass.split(' ').forEach(c => element.classList.add(c));
    });
}

// Other UI initializations
function initFooterYear() {
    const yearSpan = document.getElementById('currentYear');
    if (yearSpan) yearSpan.textContent = new Date().getFullYear();
}

function initForms() {
    document.querySelectorAll('form').forEach(form => {
        form.addEventListener('submit', (e) => {
            const submitBtn = form.querySelector('button[type="submit"]');
            if (submitBtn) {
                submitBtn.innerHTML = '<span class="spinner-border spinner-border-sm me-2"></span>Loading...';
                submitBtn.disabled = true;
            }
        });
    });
}

function initCards() {
    document.querySelectorAll('.card').forEach((card, i) => {
        setTimeout(() => card.classList.add('fade-in'), i * 100);
    });
}

function initAlerts() {
    document.querySelectorAll('.alert').forEach(alert => {
        setTimeout(() => {
            alert.classList.add('fade');
            setTimeout(() => alert.remove(), 150);
        }, 5000);
    });
}

function initTheme() {
    if (localStorage.getItem('darkMode') === 'true') {
        document.body.classList.add('dark-mode');
    }
}

function setupCityAutocomplete() {
    const popularCities = ['London', 'New York', 'Tokyo', 'Paris', 'Dubai', 'Sydney', 'Berlin', 'Mumbai'];
    const cityInputs = document.querySelectorAll('input[name="city"], input[name="city1"], input[name="city2"]');
    cityInputs.forEach(input => {
        const datalist = document.createElement('datalist');
        datalist.id = input.name + '_list';
        input.setAttribute('list', datalist.id);
        popularCities.forEach(city => {
            const opt = document.createElement('option');
            opt.value = city;
            datalist.appendChild(opt);
        });
        input.parentNode.appendChild(datalist);
    });
}

// Utility Functions
function showAlert(message, type = 'info') {
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type === 'error' ? 'danger' : type} alert-dismissible fade show`;
    alertDiv.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;

    const container = document.querySelector('.container');
    if (container) {
        container.insertBefore(alertDiv, container.firstChild);

        // Auto dismiss
        setTimeout(() => {
            alertDiv.remove();
        }, 5000);
    }
}

// Weather API Helper
async function fetchWeatherAPI(endpoint) {
    try {
        const response = await fetch(endpoint);
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        return await response.json();
    } catch (error) {
        console.error('Weather API Error:', error);
        throw error;
    }
}

// Dark mode toggle (bonus feature)
function toggleDarkMode() {
    document.body.classList.toggle('dark-mode');
    localStorage.setItem('darkMode', document.body.classList.contains('dark-mode'));
}
