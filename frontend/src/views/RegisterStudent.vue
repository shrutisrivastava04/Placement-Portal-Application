<template>
    <div class="register-page">
        <div class="register-card">
            <h2>Student Registration</h2>

            <input v-model="form.username" placeholder="Username">
            <input v-model="form.email" placeholder="Email">
            <input v-model="form.password" type="password" placeholder="Password">
            <input v-model="form.student_name" placeholder="Student Name">
            <input v-model="form.roll_no" placeholder="Roll Number">
            <input v-model="form.branch" placeholder="Branch">
            <input v-model="form.contact" placeholder="Contact Number">
            <input v-model="form.cgpa" type="number" step="0.01" placeholder="CGPA">
            <input v-model="form.passing_year" type="number" placeholder="Passing Year">

            <button @click="registerStudent">
                Register
            </button>
            <p class="message">
                {{ message }}
            </p>
            <router-link to="/login">
                Already have an account? Login.
            </router-link>
        </div>
    </div>
</template>

<script setup>

import { reactive, ref } from 'vue';
import { useRouter } from 'vue-router';
import api from "../services/api"

const router = useRouter();
const message = ref("");
const form = reactive({
    username:"", email:"", password:"", student_name:"",
    roll_no:"", branch:"", contact:"", cgpa:"", passing_year:""
});

async function registerStudent(){
    try {
        const response = await api.post("/register/student", form);
        message.value = response.data.message;

        setTimeout(()=>{
            router.push("/login")
        }, 1500);
    }
    catch (error){
        if (error.response){
            message.value=error.response.data.message;
        }
        else{
            message.value="Server not reachable.";
        }
    }
}
</script>

<style scoped>

.register-page{
    display:flex;
    justify-content: center;
    align-items:center;
    min-height: 100vh;
    background: #f5f7fb;
}

.register-card{
    width:450px;
    background: white;
    padding:40px;
    border-radius: 15px;
    box-shadow: 0 5px 20px rgba(0,0,0,.15);
}

.register-card h2{
    margin-bottom: 25px;
}

input{
    width:100%;
    margin-bottom: 15px;
    padding:12px;
    border-radius: 8px;
    border: 1px solid #ccc;
    box-sizing: border-box;
}

button{
    width: 100%;
    padding: 14px;
    border: none;
    border-radius: 8px;
    background: #ca162e;
    color:white;
    font-size: 17px;
    cursor: pointer;
}

button:hover{
    background:#b0042c;
}

p{
    margin-top:18px;
    text-align:center;
}

.message{
    text-align: center;
    margin-top: 18px;
    color:green;
}

a{
    display:block;
    text-align:center;
    margin-top:15px;
}

</style>
