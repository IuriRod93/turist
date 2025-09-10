// Animação extra para a logo e saudação
window.addEventListener('DOMContentLoaded', () => {
    const logo = document.querySelector('.logo-turist img');
    if (logo) {
        logo.addEventListener('mouseenter', () => {
            logo.style.transform = 'scale(1.15) rotate(-3deg)';
        });
        logo.addEventListener('mouseleave', () => {
            logo.style.transform = '';
        });
    }
    // Saudação animada
    const h1 = document.querySelector('h1');
    if (h1) {
        h1.style.opacity = 0;
        setTimeout(() => {
            h1.style.transition = 'opacity 1.2s';
            h1.style.opacity = 1;
        }, 400);
    }
});
