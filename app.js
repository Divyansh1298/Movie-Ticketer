const hideAlertsAfterDelay = () => {
    const alerts = document.querySelectorAll('.alert');

    if (!alerts.length) {
        return;
    }

    setTimeout(() => {
        alerts.forEach((alert) => {
            alert.style.transition = 'opacity 0.35s ease';
            alert.style.opacity = '0';
            setTimeout(() => alert.remove(), 350);
        });
    }, 3000);
};

document.addEventListener('DOMContentLoaded', hideAlertsAfterDelay);
