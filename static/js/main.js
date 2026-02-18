console.log("main.js loaded");
const roleSelection = document.getElementById('role-selection');
const loginForm = document.getElementById('login-form');
const roleInput = document.getElementById('role-input');
const dashboard = document.getElementsByClassName('bb-dashboard-grid')[0];

if (window.location.pathname == '/') {
    dashboard.classList.remove('h45');
    dashboard.classList.add('h100');
} else if (window.location.pathname == '/donor') {
    dashboard.classList.remove('h100');
    dashboard.classList.add('h45');
} else if (window.location.pathname == '/receiver') {
    dashboard.classList.remove('h100');
    dashboard.classList.add('h45');
} else if (window.location.pathname == '/admin') {
    dashboard.classList.remove('h45');
    dashboard.classList.add('h100');
    dashboard.style.width = '40%';
    document.getElementsByClassName("bb-role-card")[1].style.display = 'none';
    const roleCard = document.getElementsByClassName("bb-role-card")[0];
    roleCard.querySelector('.bb-card-title').innerText = 'Admin';
    roleCard.querySelector('.bb-card-text').style.display = 'none';
    // roleCard.querySelector('.bb-card-text')
} else if (window.location.pathname == '/admin/dashboard') {
    dashboard.style.width = '100%';
}

const logoutButton = document.getElementsByClassName('bb-navbar-links')[0];
const logoutButtonText = logoutButton.getElementsByClassName('bb-nav-link')[0];

// console.log("path: ", window.location.pathname);

if (window.location.pathname.length > 1) {
    logoutButtonText.innerText = 'Logout';
    logoutButton.addEventListener('click', function () {
        window.location.href = '/';
    });
}

function selectRole(role) {
    if (window.location.pathname == '/admin') {
        roleInput.value = 'admin';
    } else {
        roleInput.value = role;
    }
    roleSelection.style.display = 'none';
    loginForm.style.display = 'block';
    console.log(role);
}

function goBack() {
    roleSelection.style.display = 'block';
    loginForm.style.display = 'none';
    roleInput.value = '';
}

function ToggleID() {
    if (window.location.pathname == '/donor/donate') 
    {
        const idForm = document.getElementById('bb-donate-id-form');
        const mainForm = document.getElementById('bb-donate-form');
        if (idForm.style.display === 'none') {
            idForm.style.display = 'flex';
            mainForm.style.display = 'none';
        } else {
            idForm.style.display = 'none';
            mainForm.style.display = 'flex';
        }
    } 
    else if (window.location.pathname == '/receiver/request')
    {
        const idForm = document.getElementById('bb-request-id-form');
        const mainForm = document.getElementById('bb-request-form');
        if (idForm.style.display === 'none') {
            idForm.style.display = 'flex';
            mainForm.style.display = 'none';
        } else {
            idForm.style.display = 'none';
            mainForm.style.display = 'flex';
        }
    }
}


// console.log(roleSelection);
// console.log(loginForm);
// console.log(roleInput);
// console.log(changeRoleBtn);
// console.log(roleCards);





// (function () {
//     const roleSelection = document.getElementById('role-selection');
//     const loginForm = document.getElementById('login-form');
//     const roleInput = document.getElementById('role-input');
//     const changeRoleBtn = document.getElementById('change-role-btn');
//     const roleCards = document.querySelectorAll('.bb-role-card');

//     roleCards.forEach(card => {
//         card.addEventListener('click', function () {
//             const role = this.getAttribute('data-role');
//             roleInput.value = role;
//             roleSelection.style.display = 'none';
//             loginForm.style.display = 'block';
//             console.log(role);
//         });
//     });

//     changeRoleBtn.addEventListener('click', function () {
//         roleSelection.style.display = 'block';
//         loginForm.style.display = 'none';
//         roleInput.value = '';
//     });
// })()