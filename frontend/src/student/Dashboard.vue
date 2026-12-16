<template>
    <div class="dashboard">
        <h1> Welcome {{ dashboard.student_name }}</h1>
        <div class = "info">
            <p><strong>Branch:</strong> {{ dashboard.branch }}</p>
            <p><strong>CGPA:</strong> {{ dashboard.cgpa }}</p>
        </div>
        
        <div class="cards">
            <div class="card">
                <h2>{{ dashboard.approved_jobs }}</h2>
                <p>Approved Jobs</p>
            </div>

            <div class="card">
                <h2>{{ dashboard.eligible_jobs }}</h2>
                <p>Eligible Jobs</p>
            </div>

            <div class="card">
                <h2>{{ dashboard.applications }}</h2>
                <p>Applications</p>
            </div>

            <div class="card">
                <h2>{{ dashboard.shortlisted }}</h2>
                <p>Shortlisted</p>
            </div>

            <div class="card">
                <h2>{{ dashboard.interviews }}</h2>
                <p>Interviews</p>
            </div>

            <div class="card">
                <h2>{{ dashboard.placements }}</h2>
                <p>Placements</p>
            </div>
        </div>

        <div class="actions">
            <router-link to="/student/jobs">
                <button>Available Jobs</button>
            </router-link>

            <router-link to="/student/applications">
                <button>My Applications</button>
            </router-link>

            <router-link to="/student/search">
                <button>Search Jobs</button>
            </router-link>

            <router-link to="/student/profile">
                <button>Update Profile</button>
            </router-link>

            <router-link to="/student/placements">
                <button>Placement Confirmation</button>
            </router-link>

            <router-link to="/student/export">
                <button>Export Application</button>
            </router-link>
        </div>

    </div>
</template>

<script setup>

import {ref, onMounted} from "vue";
import api from "../../services/api";

const dashboard = ref({});

async function loadDashboard() {
    try {
        const response = await api.get("/student/dashboard");
        dashboard.value = response.data;
    }
    catch (err) {
        console.log(err);
    }
}

onMounted(loadDashboard);

</script>

<style scoped>

.dashboard {
    padding:40px;
    background: #f5f7fb;
    min-height:100vh;
}

.info {
    margin-bottom: 30px;
}

.cards {
    display:grid;
    grid-template-columns: repeat(auto-fit,minmax(220px,1fr));
    gap: 20px;
}

.card {
    background: white;
    padding: 25px;
    border-radius: 12px;
    box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    text-align: center;
}

.card h2{
    margin: 0;
    color: #6b00b3;
    font-size:34px;
}

.card p{
    margin-top:10px;
    color:#666;
}

.actions{
    margin-top: 40px;
    display: flex;
    gap:15px;
    flex-wrap: wrap;
}

.actions button{
    padding:12px 25px;
    border: none;
    border-radius: 8px;
    background: #6b00b3;
    color: white;
    cursor: pointer;
}

.actions button:hover{
    background: #54008d;
}

</style>
