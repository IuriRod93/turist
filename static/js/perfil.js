document.addEventListener('DOMContentLoaded', function() {
    const fileInput = document.getElementById('profile-picture');
    const profileImg = document.querySelector('.profile-picture img');

    if(fileInput) {
        fileInput.addEventListener('change', function(event) {
            const file = event.target.files[0];
            if (file) {
                const reader = new FileReader();
                reader.onload = function(e) {
                    profileImg.src = e.target.result;
                };
                reader.readAsDataURL(file);
            }
        });
    }
});
