<template>
    <div class="jobs-page">
        <h1> Available Jobs </h1>

        <div v-if="jobs.length === 0">
            No eligible jobs available.
        </div>

        <div class="job-grid">
            <div class="job-card" v-for="job in jobs" :key="job.id">
                <h2>{{ job.job_title }}</h2>

                <p><strong>Company:</strong>{{ job.company }}</p>
                <p><strong>Location:</strong>{{ job.location }}</p>
                <p><strong>Job Type:</strong>{{ job.job_type }}</p>
                <p><strong>Mode:</strong>{{ job.work_mode }}</p>
                <p><strong>Salary:</strong>{{ job.salary ?? "Not Disclosed" }}</p>
                <p><strong>Deadline:</strong>{{ job.deadline }}</p>
                
                <button @click="apply(job.id)">
                    Apply
                </button>
            </div>
        </div>
    </div>
</template>

<script setup>

import { ref, onMounted } from "vue";
import api from "../../services/api";

const jobs=ref([]);

async function loadJobs() {
    try {
        const response = await api.get("/jobs");
        jobs.value = response.data;
    }
    catch (err) {
        console.log(err);
    }
}

async function apply(id) {
    try {
        const response = await api.post(`/jobs/${id}/apply`);
        alert(response.data.message);
        loadJobs();
    }
    catch (error) {
        alert(error.response?.data?.message || "Application failed.");
    }
}

onMounted(loadJobs);

</script>

<style scoped>

.jobs-page{
    padding:40px;
    background:#f5f7fb;
    min-height: 100vh;
}

.job-grid{
    display: grid;
    grid-template-columns: repeat(auto-fit,minmax(300px,1fr));
    gap:20px;
}

.job-card{
    background: white;
    padding: 25px;
    border-radius: 12px;
    box-shadow: 0 5px 15px rgba(0,0,0,0.1);
}

button{
    margin-top:15px;
    width: 100%;
    padding: 12px;
    border: none;
    border-radius: 8px;
    background: #6b00b3;
    color: white;
    cursor: pointer;
}

button:hover{
    background: #54008d;
}

</style>
