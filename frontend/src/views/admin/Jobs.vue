<template>
    <div class="page">
        <div class="top-bar">
            <h1>Job Management</h1>

            <button @click="loadJobs">Refresh</button>
        </div>

        <table v-if="jobs.length">
            <thead>
                <tr>
                    <th>Company</th>
                    <th>Job Title</th>
                    <th>Location</th>
                    <th>Type</th>
                    <th>Mode</th>
                    <th>Status</th>
                    <th>Deadline</th>
                    <th width="320">Actions</th>
                </tr>
            </thead>

            <tbody>
                <tr 
                    v-for="job in jobs"
                    :key="job.id"
                >
        
                    <td>{{ job.company }}</td>
                    <td>{{ job.job_title }}</td>
                    <td>{{ job.location }}</td>
                    <td>{{ job.job_type }}</td>
                    <td>{{ job.work_mode }}</td>
                    <td>{{ job.status }}</td>
                    <td>{{ job.deadline }}</td>

                    <td>
                        <button class="view" @click="viewJob(job.id)">
                            View
                        </button>

                        <button class="approve" @click="approveJob(job.id)">
                            Approve
                        </button>

                        <button class="close-job" @click="closeJob(job.id)">
                            Close
                        </button>

                        <button class="delete" @click="deleteJob(job.id)">
                            Delete
                        </button>

                    </td>
            
                </tr>
            </tbody>

        </table>

        <p v-else> No jobs found. </p>

        <InfoModal
            :show="showJob" 
            title="Job Details" 
            @close="showJob = false"
        >
    
            <div v-if="selectedJob" class="details">

                <p><strong>Company</strong></p>
                <p>{{ selectedJob.company }}</p>

                <p><strong>Job Title</strong></p>
                <p>{{ selectedJob.job_title }}</p>

                <p><strong>Location</strong></p>
                <p>{{ selectedJob.location }}</p>

                <p><strong>Job Type</strong></p>
                <p>{{ selectedJob.job_type }}</p>

                <p><strong>Work Mode</strong></p>
                <p>{{ selectedJob.work_mode }}</p>

                <p><strong>Salary</strong></p>
                <p>{{ selectedJob.salary || "-" }}</p>

                <p><strong>Openings</strong></p>
                <p>{{ selectedJob.openings }}</p>

                <p><strong>Minimum CGPA</strong></p>
                <p>{{ selectedJob.min_cgpa || "-" }}</p>

                <p><strong>Eligible Branches</strong></p>
                <p>{{ selectedJob.eligible_branches || "All Branches" }}</p>

                <p><strong>Passing Year</strong></p>
                <p>{{ selectedJob.passing_year }}</p>

                <p><strong>Skills Required</strong></p>
                <p>{{ selectedJob.skills_required || "-" }}</p>

                <p><strong>Status</strong></p>
                <p>{{ selectedJob.status }}</p>

                <p><strong>Deadline</strong></p>
                <p>{{ selectedJob.deadline }}</p>

            </div>

            <hr>

            <div class="description">
                <h3>Job Description</h3>
                <p>{{ selectedJob.job_description }}</p>
            </div>
    
        </InfoModal>
    </div>
</template>

<script setup>

import { ref, onMounted } from "vue";
import api from "../../services/api";
import InfoModal from "../../components/InfoModal.vue";

const jobs = ref([]);
const selectedJob = ref(null);
const showJob = ref(false);

async function loadJobs() {
    const response = await api.get("/admin/jobs");
    jobs.value = response.data;
}

async function viewJob(id) {
    selectedJob.value = jobs.value.find(job => job.id === id);
    showJob.value = true;
}

async function approveJob(id) {
    await api.put(`/admin/job/${id}/approve`);
    loadJobs();
}

async function closeJob(id) {
    await api.put(`/admin/job/${id}/close`);
    loadJobs();
}

async function deleteJob(id) {
    if (!confirm("Delete this job?")) return;
    await api.delete(`/admin/job/${id}`);
    loadJobs();
}

onMounted(loadJobs);

</script>

<style scoped>

.page{
    padding:40px;
}

.top-bar{
    display:flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 25px;
}

h1{
    color:#620686;
}

table{
    width: 100%;
    border-collapse: collapse;
}

th,td{
    border: 1px solid #ddd;
    padding: 12px;
    text-align: center;
}

th{
    background: #620686;
    color: white;
}

button{
    padding:8px 12px;
    margin-right:6px;
    border:none;
    border-radius: 5px;
    color: #ffffff;
    cursor: pointer;
}

.view{
    background: #3498db;
}

.approve{
    background: #2ecc71;
}

.close-job{
    background: #000000;
}

.delete{
    background: #620686;
}

.details{
    display:grid;
    grid-template-columns: 180px 1fr;
    row-gap:14px;
    column-gap:20px;
}

.details p{
    margin:0;
}

hr{
    margin:25px 0;
    border:none;
    border-top: 1px solid #ddd;
}

.description h3{
    margin-top:0;
    color:#620686
}

.description p{
    margin-top: 10px;
    line-height: 1.7;
    text-align: justify;
    white-space: pre-wrap;
}

</style>
