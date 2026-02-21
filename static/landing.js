// landing.js
const clickBtn = document.getElementById('clickMe');

if (clickBtn) {   // Make sure it exists
    clickBtn.addEventListener('click', () => {
        alert('Hello! Your app is working.');
    });
}
