<template>
    <div class="page">
        <div class="card">
            <h1>Create Job Position</h1>

            <input v-model="form.job_title" placeholder="Job Title" />
            <textarea v-model="form.job_description" placeholder="Job Description"></textarea>
            <input v-model="form.location" placeholder="Location" />
            <input v-model="form.salary" type="number" placeholder="Salary Per Annum" />

            <input v-model.number="form.openings" type="number" min="1" placeholder="Number of Openings" />
            <input v-model.number="form.min_cgpa" type="number" step="0.01" min="0" max=10 placeholder="Minimum CGPA Required" />
            
            <select v-model="form.job_type">
                <option disabled value="">Select Job Type</option>
                <option value="Full_Time">Full Time</option>
                <option value="Part_Time">Part Time</option>
                <option value="Internship">Internship</option>
            </select>

            <select v-model="form.work_mode">
                <option disabled value="">Select Work Mode</option>
                <option value="On-site">On-Site</option>
                <option value="Remote">Remote</option>
                <option value="Hybrid">Hybrid</option>
            </select>

            <input v-model="form.skills_required" placeholder="Skills Required (Comma separated)" />
            <input v-model="form.eligible_branches" placeholder="Eligible Branches (Comma separated)" />
            <input v-model="form.passing_year" type="number" placeholder="Passing Year" />

            <label>Application Deadline</label>
            <input v-model="form.deadline" type="date" />

            <button @click="createJob">Create Job</button>
            <p class="message">{{ message }}</p>

        </div>
        
    </div>
</template>

<script setup>

import { reactive, ref } from "vue";
import { useRouter } from "vue-router";
import api from "../../services/api";

const router = useRouter()

const message = ref("")
const form = reactive({
    job_title: "", job_description: "", location: "", salary: "",
    job_type: "", work_mode: "", skills_required: "", eligible_branches: "",
    openings:"", min_cgpa: "", passing_year: "", deadline: ""
})

async function createJob() {
    try {
        const response = await api.post("/company/job", form)
        message.value = response.data.message
        setTimeout(() => {
            router.push("/company/jobs")
        }, 1200)
    } catch (error){
        if (error.response) {
            message.value=error.response.data.message
        }
        else {
            message.value = "Server not reachable."
        }
    }
}
</script>

<style scoped>

.page{
    display:flex;
    justify-content:center;
    padding:40px;
}

.card{
    width:700px;
    background:white;
    padding:35px;
    border-radius:12px;
    box-shadow:0 5px 15px rgba(0,0,0,0.15);
}

h1{
    color:#620686;
    margin-bottom:25px;
}

input, textarea, select{
    width:100%;
    padding:12px;
    margin-bottom:16px;
    border-radius:8px;
    border:1px solid #ccc;
    box-sizing:border-box;
}

textarea{
    resize:none;
    height:120px;
}

button{
    width:100%;
    padding:14px;
    background:#620686;
    color:white;
    border:none;
    border-radius:8px;
    cursor:pointer;
    font-size:16px;
}

button:hover{
    background:#450357;
}

.message{
    margin-top:18px;
    text-align:center;
    color:green;
}

</style>
