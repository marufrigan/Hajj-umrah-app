const API_BASE_URL = 'http://localhost:8000';

let authToken = localStorage.getItem('authToken');
let currentTab = 'tents';

// Check if user is logged in
if (authToken) {
    showDashboard();
} else {
    showLogin();
}

// Login form
document.getElementById('loginForm')?.addEventListener('submit', async (e) => {
    e.preventDefault();
    const email = document.getElementById('email').value;
    const password = document.getElementById('password').value;

    try {
        const formData = new FormData();
        formData.append('username', email);
        formData.append('password', password);

        const response = await fetch(`${API_BASE_URL}/auth/login`, {
            method: 'POST',
            body: formData
        });

        if (response.ok) {
            const data = await response.json();
            authToken = data.access_token;
            localStorage.setItem('authToken', authToken);
            showDashboard();
        } else {
            alert('Login failed');
        }
    } catch (error) {
        console.error('Login error:', error);
        alert('Login error: ' + error.message);
    }
});

// Register form
document.getElementById('registerForm')?.addEventListener('submit', async (e) => {
    e.preventDefault();
    const data = {
        name: document.getElementById('regName').value,
        contact_person: document.getElementById('regContact').value,
        phone: document.getElementById('regPhone').value,
        email: document.getElementById('regEmail').value,
        password: document.getElementById('regPassword').value
    };

    try {
        const response = await fetch(`${API_BASE_URL}/auth/registerAgency`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });

        if (response.ok) {
            const result = await response.json();
            authToken = result.access_token;
            localStorage.setItem('authToken', authToken);
            showDashboard();
        } else {
            alert('Registration failed');
        }
    } catch (error) {
        console.error('Registration error:', error);
        alert('Registration error: ' + error.message);
    }
});

// Tab switching
document.querySelectorAll('.tab-btn').forEach(btn => {
    btn.addEventListener('click', () => {
        currentTab = btn.dataset.tab;
        document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
        document.querySelectorAll('.tab-content').forEach(c => c.classList.remove('active'));
        btn.classList.add('active');
        document.getElementById(`${currentTab}Tab`).classList.add('active');
        loadTabData();
    });
});

// Tent form
document.getElementById('tentForm')?.addEventListener('submit', async (e) => {
    e.preventDefault();
    const data = {
        block: document.getElementById('tentBlock').value,
        tent_number: document.getElementById('tentNumber').value,
        gps_lat: parseFloat(document.getElementById('tentLat').value),
        gps_lng: parseFloat(document.getElementById('tentLng').value)
    };

    try {
        const response = await fetch(`${API_BASE_URL}/agency/uploadTent`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${authToken}`
            },
            body: JSON.stringify(data)
        });

        if (response.ok) {
            alert('Tent uploaded successfully');
            document.getElementById('tentForm').reset();
            loadTents();
        } else {
            alert('Failed to upload tent');
        }
    } catch (error) {
        console.error('Error:', error);
        alert('Error: ' + error.message);
    }
});

// Hotel form
document.getElementById('hotelForm')?.addEventListener('submit', async (e) => {
    e.preventDefault();
    const data = {
        name: document.getElementById('hotelName').value,
        gps_lat: parseFloat(document.getElementById('hotelLat').value),
        gps_lng: parseFloat(document.getElementById('hotelLng').value),
        floor: document.getElementById('hotelFloor').value ? parseInt(document.getElementById('hotelFloor').value) : null,
        room: document.getElementById('hotelRoom').value || null
    };

    try {
        const response = await fetch(`${API_BASE_URL}/agency/uploadHotel`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${authToken}`
            },
            body: JSON.stringify(data)
        });

        if (response.ok) {
            alert('Hotel uploaded successfully');
            document.getElementById('hotelForm').reset();
            loadHotels();
        } else {
            alert('Failed to upload hotel');
        }
    } catch (error) {
        console.error('Error:', error);
        alert('Error: ' + error.message);
    }
});

// Load data functions
async function loadTents() {
    try {
        const response = await fetch(`${API_BASE_URL}/agency/tents`, {
            headers: { 'Authorization': `Bearer ${authToken}` }
        });
        if (response.ok) {
            const tents = await response.json();
            const list = document.getElementById('tentsList');
            list.innerHTML = tents.map(tent => `
                <div class="list-item">
                    <h3>Block ${tent.block} - Tent ${tent.tent_number}</h3>
                    <p>Location: ${tent.gps_lat}, ${tent.gps_lng}</p>
                </div>
            `).join('');
        }
    } catch (error) {
        console.error('Error loading tents:', error);
    }
}

async function loadHotels() {
    try {
        const response = await fetch(`${API_BASE_URL}/agency/hotels`, {
            headers: { 'Authorization': `Bearer ${authToken}` }
        });
        if (response.ok) {
            const hotels = await response.json();
            const list = document.getElementById('hotelsList');
            list.innerHTML = hotels.map(hotel => `
                <div class="list-item">
                    <h3>${hotel.name}</h3>
                    <p>Location: ${hotel.gps_lat}, ${hotel.gps_lng}</p>
                    ${hotel.floor ? `<p>Floor: ${hotel.floor}, Room: ${hotel.room || 'N/A'}</p>` : ''}
                </div>
            `).join('');
        }
    } catch (error) {
        console.error('Error loading hotels:', error);
    }
}

async function loadPilgrims() {
    try {
        const response = await fetch(`${API_BASE_URL}/agency/pilgrims`, {
            headers: { 'Authorization': `Bearer ${authToken}` }
        });
        if (response.ok) {
            const pilgrims = await response.json();
            const list = document.getElementById('pilgrimsList');
            list.innerHTML = pilgrims.map(pilgrim => `
                <div class="list-item">
                    <h3>${pilgrim.name}</h3>
                    <p>Phone: ${pilgrim.phone}</p>
                    <p>Language: ${pilgrim.language}</p>
                </div>
            `).join('');
        }
    } catch (error) {
        console.error('Error loading pilgrims:', error);
    }
}

function loadTabData() {
    if (currentTab === 'tents') loadTents();
    else if (currentTab === 'hotels') loadHotels();
    else if (currentTab === 'pilgrims') loadPilgrims();
}

function showLogin() {
    document.getElementById('loginSection').style.display = 'block';
    document.getElementById('dashboardSection').style.display = 'none';
    document.getElementById('logoutBtn').style.display = 'none';
}

function showDashboard() {
    document.getElementById('loginSection').style.display = 'none';
    document.getElementById('dashboardSection').style.display = 'block';
    document.getElementById('logoutBtn').style.display = 'block';
    loadTabData();
}

// Logout
document.getElementById('logoutBtn')?.addEventListener('click', () => {
    authToken = null;
    localStorage.removeItem('authToken');
    showLogin();
});

// Register/Login toggle
document.getElementById('registerLink')?.addEventListener('click', (e) => {
    e.preventDefault();
    document.getElementById('loginForm').parentElement.style.display = 'none';
    document.getElementById('registerCard').style.display = 'block';
});

document.getElementById('loginLink')?.addEventListener('click', (e) => {
    e.preventDefault();
    document.getElementById('registerCard').style.display = 'none';
    document.getElementById('loginForm').parentElement.style.display = 'block';
});

