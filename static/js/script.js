document.addEventListener('DOMContentLoaded', function() {

    // Smooth scrolling for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            e.preventDefault();

            const targetId = this.getAttribute('href');
            if (targetId === '#') return;

            const targetElement = document.querySelector(targetId);
            if (targetElement) {
                targetElement.scrollIntoView({
                    behavior: 'smooth'
                });
            }
        });
    });
});

/* salary slider */
const slider = document.getElementById('salary-range');
const salaryOutput = document.getElementById('salaryOutput');
salaryOutput.value = slider.value;

slider.addEventListener('input', function() {
    salaryOutput.value = this.value;
});

/*profile*/
document.addEventListener('DOMContentLoaded', function() {
            // Get DOM elements
            const editProfileBtn = document.getElementById('editProfileBtn');
            const saveProfileBtn = document.getElementById('saveProfileBtn');
            const changePhotoBtn = document.getElementById('changePhotoBtn');
            const photoUpload = document.getElementById('photoUpload');
            const editIcons = document.querySelectorAll('.edit-icon');
            const profileContents = document.querySelectorAll('.profile-content');
            const editFields = document.querySelectorAll('.edit-field');
            const removeButtons = document.querySelectorAll('.remove-btn');
            const addExperienceBtn = document.getElementById('addExperienceBtn');
            const addTrainingBtn = document.getElementById('addTrainingBtn');
            const addQualificationBtn = document.getElementById('addQualificationBtn');

            // Toggle edit mode
            let editMode = false;

            // Edit button click event
            editProfileBtn.addEventListener('click', function() {
                toggleEditMode(true);
            });

            // Save button click event
            saveProfileBtn.addEventListener('click', function() {
                toggleEditMode(false);
                saveProfileData();
                alert('Profile updated successfully!');
            });

            // Change photo button event
            changePhotoBtn.addEventListener('click', function() {
                photoUpload.click();
            });

            // Photo upload change event
            photoUpload.addEventListener('change', function(e) {
                if (e.target.files && e.target.files[0]) {
                    const reader = new FileReader();
                    reader.onload = function(e) {
                        document.querySelector('.profile-img').src = e.target.result;
                    };
                    reader.readAsDataURL(e.target.files[0]);
                }
            });

            // Edit icons click events
            editIcons.forEach((icon, index) => {
                icon.addEventListener('click', function() {
                    if (editMode) {
                        profileContents[index].style.display = 'none';
                        editFields[index].style.display = 'block';
                    }
                });
            });

            // Remove buttons events
            removeButtons.forEach(button => {
                button.addEventListener('click', function() {
                    this.closest('.experience-edit-item, .training-edit-item, .qualification-edit-item').remove();
                });
            });

            // Add experience button event
            addExperienceBtn.addEventListener('click', function() {
                const experienceItem = document.querySelector('.experience-edit-item').cloneNode(true);
                experienceItem.querySelectorAll('input, textarea').forEach(input => {
                    input.value = '';
                });
                experienceItem.querySelector('.remove-btn').addEventListener('click', function() {
                    this.closest('.experience-edit-item').remove();
                });
                this.before(experienceItem);
            });

            // Add training button event
            addTrainingBtn.addEventListener('click', function() {
                const trainingItem = document.querySelector('.training-edit-item').cloneNode(true);
                trainingItem.querySelectorAll('input, textarea').forEach(input => {
                    input.value = '';
                });
                trainingItem.querySelector('.remove-btn').addEventListener('click', function() {
                    this.closest('.training-edit-item').remove();
                });
                this.before(trainingItem);
            });

            // Add qualification button event
            addQualificationBtn.addEventListener('click', function() {
                const qualificationItem = document.querySelector('.qualification-edit-item').cloneNode(true);
                qualificationItem.querySelectorAll('input, textarea').forEach(input => {
                    input.value = '';
                });
                qualificationItem.querySelector('.remove-btn').addEventListener('click', function() {
                    this.closest('.qualification-edit-item').remove();
                });
                this.before(qualificationItem);
            });

            // Toggle edit mode function
            function toggleEditMode(isEdit) {
                editMode = isEdit;

                if (isEdit) {
                    editProfileBtn.style.display = 'none';
                    saveProfileBtn.style.display = 'block';
                    editIcons.forEach(icon => {
                        icon.style.cursor = 'pointer';
                        icon.style.color = 'var(--primary-color)';
                    });
                } else {
                    editProfileBtn.style.display = 'block';
                    saveProfileBtn.style.display = 'none';
                    editIcons.forEach(icon => {
                        icon.style.cursor = 'default';
                        icon.style.color = 'inherit';
                    });
                    editFields.forEach(field => field.style.display = 'none');
                    profileContents.forEach(content => content.style.display = 'block');
                }
            }

            // Save profile data function
            function saveProfileData() {
                // Save personal information
                const personalInputs = document.querySelectorAll('#editPersonal input, #editPersonal select');
                document.querySelector('#profilePersonal .col-md-6:first-child').innerHTML = `
                    <p><strong>First Name:</strong> ${personalInputs[0].value}</p>
                    <p><strong>Middle Name:</strong> ${personalInputs[1].value}</p>
                    <p><strong>Last Name:</strong> ${personalInputs[2].value}</p>
                    <p><strong>Gender:</strong> ${personalInputs[3].value}</p>
                `;
                document.querySelector('#profilePersonal .col-md-6:last-child').innerHTML = `
                    <p><strong>Date of Birth:</strong> ${personalInputs[4].value}</p>
                    <p><strong>Phone:</strong> ${personalInputs[5].value}</p>
                    <p><strong>Email:</strong> ${personalInputs[6].value}</p>
                    <p><strong>Status:</strong> ${personalInputs[7].checked ? 'Active' : 'Inactive'}</p>
                `;

                // Save skills
                const skillsData = document.querySelector('#editSkills textarea').value.split(',');
                let skillsHTML = '';

                skillsData.forEach(skill => {
                    skillsHTML += `<span class="skill-badge">${skill.trim()}</span>`;
                });

                document.getElementById('profileSkills').innerHTML = skillsHTML;

                // Save social links
                const socialInputs = document.querySelectorAll('#editSocial input');
                document.getElementById('profileSocial').innerHTML = `
                    <p><i class="fab fa-linkedin me-2 text-primary"></i> ${socialInputs[0].value}</p>
                    <p><i class="fab fa-github me-2 text-primary"></i> ${socialInputs[1].value}</p>
                    <p><i class="fab fa-twitter me-2 text-primary"></i> ${socialInputs[2].value}</p>
                    <p><i class="fas fa-globe me-2 text-primary"></i> ${socialInputs[3].value}</p>
                `;
            }
        });

