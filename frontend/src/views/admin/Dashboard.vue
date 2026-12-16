<template>
    <div class="dashboard">
        <h1> Admin Dashboard </h1>

        <div class="cards">
            
            <div class="card">
                <h2>{{ stats.total_students }}</h2>
                <p>Students</p>
            </div>

            <div class="card">
                <h2>{{ stats.total_companies }}</h2>
                <p>Companies</p>
            </div>

            <div class="card">
                <h2>{{ stats.total_jobs }}</h2>
                <p>Jobs</p>
            </div>

            <div class="card">
                <h2>{{ stats.total_applications }}</h2>
                <p>Applications</p>
            </div>

        </div>

        <div class="actions">

            <router-link to="/admin/companies">
                <button>Manage Companies</button>
            </router-link>

            <router-link to="/admin/students">
                <button>Manage Students</button>
            </router-link>

            <router-link to="/admin/jobs">
                <button>Manage Jobs</button>
            </router-link>

            <router-link to="/admin/applications">
                <button>Manage Applications</button>
            </router-link>

        </div>

    </div>
</template>

<script setup>

import {ref, onMounted} from "vue";
import api from "../../services/api";

const stats = ref({total_students:0, total_companies:0, total_jobs:0, total_applications:0})

async function loadDashboard() {
    try {
        const response = await api.get("/admin/dashboard")
        stats.value = response.data
    } catch (error) {
        console.log(error)
    }
}

onMounted(loadDashboard)

</script>

<style scoped>

.dashboard{
    padding:40px;
}

h1{
    color:#620686;
}

.cards{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap:25px;
    margin:35px 0;
}

.card{
    background: white;
    border-radius:12px;
    box-shadow:0 5px 15px rgba(0,0,0,0.15);
    text-align:center;
    padding:30px;
}

.card h2{
    color:#620686;
    font-size:38px;
    margin:0;
}

.actions{
    display: grid;
    grid-template-columns: repeat(2,250px);
    gap:20px;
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
    text-decoration: none;
}

</style>
