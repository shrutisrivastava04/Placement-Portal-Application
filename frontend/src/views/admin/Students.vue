<template>
    <div class="page">
        <div class="top-bar">
            <h1>Student Management</h1>
            <input
                v-model="search" @keyup.enter="searchStudents"
                placeholder="Search by name, roll number or contact..." />

                <button @click="searchStudents">Search</button>
                <button @click="loadStudents">Refresh</button>
        </div>

        <table v-if="students.length">
            <thead>
                <tr>
                    <th>Name</th>
                    <th>Username</th>
                    <th>Email</th>
                    <th>Roll Number</th>
                    <th>Branch</th>
                    <th>CGPA</th>
                    <th>Status</th>
                    <th width="320">Actions</th>
                </tr>
            </thead>

            <tbody>
                <tr v-for="student in students" :key="student.id">
                    
                    <td>{{ student.student_name || student.username }}</td>
                    <td>{{ student.username }}</td>
                    <td>{{ student.email }}</td>
                    <td>{{ student.roll_no }}</td>
                    <td>{{ student.branch }}</td>
                    <td>{{ student.cgpa }}</td>
                    <td>{{ student.status }}</td>

                    <td>
                        <button class="profile" @click="viewProfile(student.id)">
                            Profile
                        </button>

                        <button class="blacklist" @click="blacklist(student.id)">
                            Blacklist
                        </button>

                        <button class="deactivate" @click="deactivate(student.id)">
                            Deactivate
                        </button>
                    </td>

                </tr>
            </tbody>

        </table>

        <p v-else> No students found. </p>

        <InfoModal
            :show="showProfile"
            title="Student Profile"
            @close="showProfile = false"
        >
            <div class="profile-grid">
                
                <p><strong>Name</strong></p>
                <p>{{ selectedStudent.student_name }}</p>

                <p><strong>Username</strong></p>
                <p>{{ selectedStudent.username }}</p>

                <p><strong>Email</strong></p>
                <p>{{ selectedStudent.email }}</p>

                <p><strong>Roll Number</strong></p>
                <p>{{ selectedStudent.roll_no }}</p>

                <p><strong>Branch</strong></p>
                <p>{{ selectedStudent.branch }}</p>

                <p><strong>CGPA</strong></p>
                <p>{{ selectedStudent.cgpa }}</p>

                <p><strong>Contact</strong></p>
                <p>{{ selectedStudent.contact }}</p>

                <p><strong>Passing Year</strong></p>
                <p>{{ selectedStudent.passing_year }}</p>

                <p><strong>Skills</strong></p>
                <p>{{ selectedStudent.skills }}</p>

                <p><strong>Bio</strong></p>
                <p>{{ selectedStudent.bio }}</p>

                <p><strong>Gender</strong></p>
                <p>{{ selectedStudent.gender }}</p>

                <p><strong>Age</strong></p>
                <p>{{ selectedStudent.age }}</p>

            </div>
        
        </InfoModal>

    </div>
</template>

<script setup>

import { ref, onMounted } from "vue";
import api from "../../services/api"
import InfoModal from "../../components/InfoModal.vue"


const students = ref([])
const search = ref("")

const selectedStudent = ref(null)
const showProfile = ref(false)

async function loadStudents() {
    const response = await api.get("/admin/students")
    students.value = response.data
}

async function searchStudents() {
    if(!search.value.trim()) {
        loadStudents()
        return
    }

    const response = await api.get("/admin/students/search", {
        params: {
            q: search.value
        }
    })

    students.value = response.data
}

async function blacklist(id){
    await api.put(`/admin/student/${id}/blacklist`)
    loadStudents()
}

async function deactivate(id){
    await api.put(`/admin/student/${id}/deactivate`)
    loadStudents()
}

async function viewProfile(id) {
    const response = await api.get(`/admin/student/${id}`)

    selectedStudent.value = response.data
    showProfile.value = true

}

onMounted(loadStudents)

</script>

<style scoped>

.page{
    padding:30px;
}

.top-bar{
    display:flex;
    gap:12px;
    margin-bottom:25px;
    align-items:center;
}

.top-bar input{
    width: 320px;
    padding:10px;
}

h1{
    color:#6a1b9a;
}

input{
    padding:10px;
    width:260px;
}

table{
    width:100%;
    border-collapse: collapse;
}

th, td{
    border:1px solid #ddd;
    padding:12px;
    text-align:center;
}

th{
    background:#620686;
    color:white;
}

button{
    margin-right:8px;
    padding:8px 12px;
    border:none;
    color:white;
    cursor:pointer;
    border-radius: 5px;
    background:#620686;
}

.profile{
    background: #3498db;
}

.blacklist{
    background:#000000
}

.deactivate{
    background:#c62828
}

.profile-grid{
    display:grid;
    grid-template-columns: 170px 1fr;
    row-gap:14px;
    column-gap:18px;
}

.profile-grid p{
    margin:0;
}

</style>
