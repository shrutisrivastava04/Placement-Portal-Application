<template>
    <div class="login-page">
        <div class="left-panel">
        <h1>Placement Portal Login</h1>
        <p class="subtitle">
            Placement Portal Management System
        </p>
        
        </div>

        <div class="login-card">
            <h2>Login</h2>
            <input 
                v-model="email"
                type="email"
                placeholder="Email"
            />

            <input
                v-model="password"
                type="password"
                placeholder="Password"
            />

            <button @click="login">
                Login
            </button>

            <p class="message"
                :style="{ color: message.includes('Successful') ? 'green' : 'red' }"
            > 
                {{ message }}
            </p>
        
        <div class="register-links">
            <p>Don't have an account?</p>
            <router-link to="/register/student" class="register-btn">
                Register as Student
            </router-link>

            <router-link to="/register/company" class="register-btn company">
                Register as Company
            </router-link>
        </div>

        </div>
    </div>
</template>

<script setup>

import { ref } from "vue";
import { useRouter } from "vue-router";
import api from "../services/api";
const router = useRouter();

const email = ref("");
const password = ref("");
const message = ref("")

async function login() {
    try {
        const response = await api.post("/login", {
            email: email.value,
            password: password.value
        });

        localStorage.setItem("token", response.data.access_token);
        localStorage.setItem("role", response.data.role);
        localStorage.setItem("username", response.data.username);
        message.value = "Login Successful!";

        if (response.data.role === "admin") {
            router.push("/admin");
        }
        else if (response.data.role === "company") {
            router.push("/company")
        }
        else {
            router.push("/student")
        }
    }
    catch (error) {
        if (error.response) {
            message.value = error.response.data.message;
        }
        else {
            message.value = "Server not reachable!";
        }
    }
}
</script>

<style scoped>

.login-page{
    height: 100vh;
    display:flex;
    justify-content:space-evenly;
    align-items: center;
    background: #f5f7fb;
}

.left-panel{
    max-width: 500px;
}

.left-panel h1{
    font-size: 52px;
    color: #620686;
    margin-bottom: 10px;
}

.subtitle{
    font-size: 20px;
    color:#555;
    margin-bottom: 30px;
}

.left-panel ul{
    list-style:none;
    padding:0;
}

.left-panel li{
    font-size: 20px;
    margin: 18px 0;
}

.login-card{
    width: 400px;
    padding: 40px;
    background: white;
    border-radius: 15px;
    box-shadow: 0 8px 25px rgba(0,0,0,0.15);
}

.login-card h2{
    margin-bottom: 25px;
}

input{
    width:370px;
    margin-bottom:18px;
    border-radius: 8px;
    border: 1px solid #ccc;
    padding:14px;
    font-size: 16px;
}

button{
    width: 100%;
    padding: 14px;
    border: none;
    border-radius: 8px;
    background: #740493;
    color:white;
    font-size: 17px;
    cursor: pointer;
}

button:hover{
    background: #450357;
}

.message{
    text-align: center;
    color: green;
    margin-top: 18px;
}

.register-links{
    margin-top:25px;
    text-align:center;
}

.register-links p{
    color:#666;
    margin-bottom:15px;
}

.register-btn{
    display: block;
    text-decoration: none;
    background: #eeeeee;
    color:#333;
    padding:12px;
    border-radius:8px;
    margin-bottom:12px;
    font-weight:600;
}

.register-btn:hover{
    background: #740493;
    color:white;
}

.company{
    background: #f5f5f5;
}
</style>
