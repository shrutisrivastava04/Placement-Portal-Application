<template>
    <div class="page">
        <div class="top-bar">
            <h1>Applicants</h1>

            <button @click="$router.back()"> <- Back </button>
        </div>

        <table v-if="applications.length">
            <thead>
                <tr>
                    <th>Student</th>
                    <th>Branch</th>
                    <th>CGPA</th>
                    <th>Status</th>
                    <th>Resume</th>
                    <th>Interview Date</th>
                    <th width="250">Actions</th>
                </tr>
            </thead>

            <tbody>
                <tr v-for="app in applications" :key="app.application_id">
                    <td>{{ app.student_name }}</td>
                    <td>{{ app.branch }}</td>
                    <td>{{ app.cgpa }}</td>
                    <td>{{ app.status }}</td>
                    <td>{{ app.resume }}</td>
                    <td>{{ app.interview_date || "-" }}</td>
                    <td>
                        <button class="shortlist" @click="updateStatus(app.application_id, 'Shortlisted')" v-if="app.status==='Applied'">Shortlist</button>
                        <button class="interview" @click="openInterviewModal(app.application_id)" v-if="app.status==='Shortlisted'">Schedule Interview</button>


                        <button class="select" @click="openSelectionModal(app.application_id)" v-if="app.status==='Interview'">Select</button>
                        <button class="reject" @click="updateStatus(app.application_id,'Rejected')" v-if="app.status!=='Rejected' && app.status!=='Selected'">Reject</button>

                    </td>
                </tr>
            </tbody>
        </table>

        <div v-if="showInterviewModal"
        class="modal-overlay"
        @click.self="showInterviewModal=false">

        <div class="modal">

        <h2>Schedule Interview</h2>

        <label>Date</label>

        <input
            type="date"
            v-model="interview.date"
        >

        <label>Time</label>

        <input
            type="time"
            v-model="interview.time"
        >

        <div class="buttons">

            <button
                class="cancel"
                @click="showInterviewModal=false"
            >
                Cancel
            </button>

            <button
                class="save"
                @click="scheduleInterview"
            >
                Schedule
            </button>

        </div>

    </div>

</div>

        <div
    v-if="showSelectionModal"
    class="modal-overlay"
    @click.self="showSelectionModal=false"
>

    <div class="modal">

        <h2>Select Candidate</h2>

        <label>Joining Date</label>

        <input
            type="date"
            v-model="joiningDate"
        >

        <div class="buttons">

            <button
                class="cancel"
                @click="showSelectionModal=false"
            >
                Cancel
            </button>

            <button
                class="save"
                @click="confirmSelection"
            >
                Confirm Selection
            </button>

        </div>

    </div>

</div>
        
        <p v-else>No applications yet.</p>
    </div>
</template>

<script setup>

import { ref,onMounted } from "vue";
import { useRoute } from "vue-router";
import api from "../../services/api";

const route = useRoute();

const applications = ref([]);

const showInterviewModal = ref(false)
const selectedApplication = ref(null)
const interview = ref({date: "", time:""})

const showSelectionModal = ref(false)
const joiningDate = ref("")

async function loadApplicants(){

    const response = await api.get(
        `/company/job/${route.params.id}/applicants`
    );

    applications.value = response.data;

}

async function updateStatus(id,status){

    let endpoint="";

    if (status == "Shortlisted") {
        endpoint = "shortlist";
    }

    else if (status == "Selected") {
        endpoint = "select";
    }

    else if (status == "Rejected") {
        endpoint = "reject";
    }

    await api.put(
        `/company/application/${id}/${endpoint}`,
        {
            feedback: ""
        }
    );

    loadApplicants();

}

function openInterviewModal(applicationID){
    selectedApplication.value = applicationID

    interview.value = {
        date:"", time:""
    }

    showInterviewModal.value=true
}

function openSelectionModal(applicationID){
    selectedApplication.value = applicationID
    joiningDate.value=""
    showSelectionModal.value=true
}

async function scheduleInterview(){

    await api.put(

        `/company/application/${selectedApplication.value}/interview`,

        {
            interview_date:
                `${interview.value.date} ${interview.value.time}`
        }

    )

    showInterviewModal.value = false

    loadApplicants()

}

async function confirmSelection(){

    await api.put(

        `/company/application/${selectedApplication.value}/select`,

        {
            joining_date: joiningDate.value
        }

    )

    showSelectionModal.value = false

    loadApplicants()

}

onMounted(loadApplicants);

</script>

<style scoped>

.page{
    padding:30px;
}

.top-bar{
    display:flex;
    justify-content:space-between;
    margin-bottom:25px;
}

h1{
    color:#620686;
}

table{
    width:100%;
    border-collapse:collapse;
}

th,td{
    border:1px solid #ddd;
    padding:12px;
    text-align:center;
}

th{
    background:#620686;
    color:white;
}

button{

    padding:8px 12px;
    border:none;
    border-radius:6px;
    color:white;
    cursor:pointer;
    margin-right:6px;

}

.shortlist{
    background:#f39c12;
}

.select{
    background:#2ecc71;
}

.reject{
    background:#e74c3c;
}

a{
    color:#3498db;
    text-decoration:none;
}

.interview{
    background:#9b59b6;
}

.modal-overlay{
    position:fixed;
    inset:0;
    background:rgba(0,0,0,.45);

    display:flex;
    justify-content:center;
    align-items:center;
}

.modal{

    width:400px;

    background:white;

    border-radius:10px;

    padding:30px;

}

.modal h2{

    margin-top:0;
    color:#620686;

}

.modal input{

    width:100%;

    padding:10px;

    margin-bottom:18px;

    border-radius:6px;

    border:1px solid #ccc;

    box-sizing:border-box;

}

.buttons{

    display:flex;

    justify-content:flex-end;

    gap:10px;

}

.cancel{

    background:#888;

}

.save{

    background:#620686;

}

</style>
