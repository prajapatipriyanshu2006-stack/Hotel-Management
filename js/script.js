// Navbar Scroll Effect
window.addEventListener('scroll', () => {
    const navbar = document.getElementById('navbar');
    if (window.scrollY > 50) {
        navbar.classList.add('scrolled');
    } else {
        navbar.classList.remove('scrolled');
    }
});

// Toast Notification Helper
function showToast(message, isError = false) {
    const toast = document.getElementById('toast');
    if (!toast) return;
    
    toast.textContent = message;
    if (isError) {
        toast.style.borderLeftColor = '#e74c3c';
    } else {
        toast.style.borderLeftColor = 'var(--accent-color)';
    }
    
    toast.classList.add('show');
    setTimeout(() => {
        toast.classList.remove('show');
    }, 3000);
}

// Booking Form Submission
const bookingForm = document.getElementById('bookingForm');
if (bookingForm) {
    bookingForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const btn = bookingForm.querySelector('button[type="submit"]');
        btn.textContent = 'Processing...';
        btn.disabled = true;

        const data = {
            name: document.getElementById('name').value,
            email: document.getElementById('email').value,
            room_type: document.getElementById('room_type').value,
            check_in: document.getElementById('check_in').value,
            check_out: document.getElementById('check_out').value
        };

        try {
            // Assume backend is running on port 5000
            const response = await fetch('http://localhost:5000/api/bookings', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(data)
            });

            const result = await response.json();

            if (response.ok) {
                showToast('Booking successful! We will contact you shortly.');
                bookingForm.reset();
            } else {
                showToast(result.error || 'Booking failed. Please try again.', true);
            }
        } catch (error) {
            console.error('Error:', error);
            showToast('Network error. Is the backend running?', true);
        } finally {
            btn.textContent = 'Confirm Booking';
            btn.disabled = false;
        }
    });
}
