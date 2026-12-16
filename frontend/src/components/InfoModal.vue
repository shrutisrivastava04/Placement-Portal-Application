<template>
  <div v-if="show" class="overlay" 
    @click.self="$emit('close')">

    <div class="modal">
      <div class="header">
        <h2>{{ title }}</h2>
        <button class="close"
          @click="$emit('close')">
        X
        </button>
      </div>

      <div class="content">
        <slot></slot>
      </div>

    </div>
  </div>
</template>

<script setup>

defineProps({
  show: Boolean, title: String
})

defineEmits(['close'])

</script>

<style scoped>

.overlay{
  position:fixed;
  inset:0;
  background:rgba(0,0,0,0.45);

  display:flex;
  justify-content: center;
  align-items: center;

  z-index:1000;
}

.modal{
  width:650px;
  max-width: 90vw;
  background: white;
  border-radius: 12px;
  box-shadow: 0 15px 35px rgba(0,0,0,0.25);
  overflow: hidden;
}

.header{
  display: flex;
  justify-content: space-between;
  align-items: center;
  background: #620686;
  color: white;
  padding: 18px 25px;
}

.header h2{
  margin: 0;
}

.close{
  width: 35px;
  height: 35px;
  border:none;
  border-radius:50%;
  cursor:pointer;
  background: white;
  color:#620686;
  font-size: 18px;
  font-weight: bold;
}

.content{
  padding: 30px;
}

</style>
