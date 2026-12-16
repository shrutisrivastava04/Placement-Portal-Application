<template>
    <div class="dashboard">
        <h1>Welcome {{ stats.company }}!</h1>

        <div class="cards">

            <div class="card">
                <h2>{{ stats.total_jobs }}</h2>
                <p>Total Jobs</p>
            </div>

            <div class="card">
                <h2>{{ stats.total_applications }}</h2>
                <p>Applications</p>
            </div>

            <div class="card">
                <h2>{{ stats.shortlisted }}</h2>
                <p>Shortlisted</p>
            </div>

            <div class="card">
                <h2>{{ stats.selected }}</h2>
                <p>Selected</p>
            </div>

        
        </div>

        <div class="actions">

            <router-link to="/company/jobs">
                <button>Manage Jobs</button>
            </router-link>
        
        </div>
    
    </div>

</template>

<script setup>

import { ref, onMounted } from "vue";
import api from "../../services/api";

const stats = ref({
    company: "",
    total_jobs: 0,
    total_applications: 0,
    shortlisted: 0,
    selected: 0
})

async function loadDashboard() {
    const response = await api.get("/company/dashboard");
    stats.value = response.data;
}

onMounted(loadDashboard);

</script>

<style scoped>

.dashboard{
    padding: 40px;
}

h1{
    color:#620686;
}

.cards{
    display:grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap:25px;
    margin:35px 0;
}

.card{
    background: white;
    border-radius:12px;
    padding: 30px;
    text-align: center;
    box-shadow: 0 5px 15px rgba(0,0,0,0.15);
}

.card h2{
    margin:0;
    color:#620686;
    font-size: 40px;
}

.actions{
    display: grid;
    grid-template-columns: 250px 250px;
    gap: 20px;
}

button{
    width: 100%;
    padding:15px;
    border:none;
    border-radius: 8px;
    cursor:pointer;
    background: #620686;
    color:white;
    font-size:16px;
}

button:hover{
    background:#450357;
}

a{
    text-decoration:none;
}

</style>
