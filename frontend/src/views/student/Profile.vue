<template>
    <div class="page">
        <h2>Update Profile</h2>

        <div class="card">

            <input v-model="form.student_name" placeholder="Student Name">
            <input v-model="form.branch" placeholder="Branch">
            <input v-model="form.contact" placeholder="Contact">
            <input v-model="form.cgpa" type="number" placeholder="CGPA">
            <input v-model="form.skills" placeholder="Skills">
            <input v-model="form.gender" placeholder="Gender">
            <input v-model="form.age" type="number" placeholder="Age">
            <input v-model="form.resume" placeholder="Resume Link">
            <input v-model="form.passing_year" type="number" placeholder="Passing Year">

            <textarea v-model="form.bio" placeholder="Bio"></textarea>

            <button @click="saveProfile">
                Save Profile
            </button>

            <p>{{ message }}</p>

        </div>
    </div>
</template>

<script setup>

import{reactive,ref,onMounted} from "vue";
import api from "../../services/api"

const message=ref("")
const form=reactive({
    student_name:"", branch:"", contact:"", cgpa:"", skills:"", 
    gender:"", age: "", resume: "", passing_year:"", bio:""
})

onMounted(loadProfile)

async function loadProfile() {
    try {
        const response = await api.get("/profile")
        Object.assign(form, response.data.student)
    }
    catch (error){
        console.log(error)
    }
}

async function saveProfile() {
    try {
        const response = await api.put("/student/profile", form)
        message.value = response.data.message
    } catch (error) {
        if (error.response){
            message.value=error.response.data.message
        }
        else{
            message.value="Server not reachable."
        }
    }
}
</script>

<style scoped>

.page{
    padding: 30px;
}

.card{
    width:600px;
    margin:auto;
    display: flex;
    flex-direction: column;
    gap:15px;
}

h2{
    margin: 0;
    color: #6b00b3;
    font-size:34px;
}

input,textarea{
    padding:12px;
}

textarea{
    height:120px;
}

button{
    padding: 14px;
    border: none;
    border-radius: 8px;
    background: #740493;
    color:white;
    font-size: 17px;
    cursor: pointer;
}

button:hover{
    background: #54008d;
}
</style>
