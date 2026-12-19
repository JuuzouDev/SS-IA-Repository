<template>
  <v-container
    fluid
    class="login-background fill-height pa-4"
  >
    <v-row
      align="center"
      justify="center"
      class="fill-height ma-0"
    >
      <v-col cols="12" sm="8" md="5" lg="4" class="d-flex justify-center">
        <v-card elevation="0" max-width="450" class="login-card w-100 pa-7">

          <!-- Etiqueta institucional -->
          <div class="login-badge">
            UNAM · FES Cuautitlán
          </div>

          <v-card-title class="text-h4 font-weight-black pa-0 mb-2 login-title">
            Iniciar Sesión
          </v-card-title>

          <v-card-subtitle class="text-body-1 pa-0 mb-6 login-subtitle">
            Ingresa tus credenciales para acceder.
          </v-card-subtitle>

          <!-- Formulario -->
          <v-form @submit.prevent="handleLogin">
            <v-text-field
              label="Usuario"
              v-model="usuario"
              variant="outlined"
              density="comfortable"
              color="#002b7a"
              prepend-inner-icon="mdi-email-outline"
              placeholder="User"
              class="mb-3"
            />

            <v-text-field
              label="Contraseña"
              v-model="password"
              type="password"
              variant="outlined"
              density="comfortable"
              color="#002b7a"
              prepend-inner-icon="mdi-lock-outline"
              class="mb-5"
            />

            <v-btn
              block
              size="x-large"
              type="submit"
              elevation="2"
              class="login-btn font-weight-bold"
            >
              Entrar
            </v-btn>
          </v-form>

          <div class="d-flex flex-column align-start mt-6">
            <router-link to="/forgot-password" class="custom-link">
              ¿Olvidaste tu contraseña?
            </router-link>
          </div>

        </v-card>
      </v-col>
    </v-row>
  </v-container>
</template>

<script>
import { loginUser } from '@/services/login-conect';

export default {
  name: 'LoginView',
  data() {
    return {
      usuario: '',
      password: '',
    };
  },
  methods: {
    async handleLogin() {
      // 1. Validar que los campos no estén vacíos antes de disparar la lógica
      if (!this.usuario || !this.password) return;

      try {
        const response = await loginUser({
          user: this.usuario,
          password: this.password,
        });

        if (response) {
          console.log('Login exitoso');
          // Usar el router de forma segura
          this.$router.push('/inicio');
        }
      } catch (error) {
        console.error('Error capturado:', error.message);
      }
    },
  },
};
</script>

<style scoped>
.login-background {
  position: relative;
  min-height: 100vh;
  width: 100%;
  background-image:
    linear-gradient(
      180deg,
      rgba(0, 21, 56, 0.25) 0%,
      rgba(0, 21, 56, 0.42) 100%
    ),
    url('@/assets/fondo2.jpeg');
  background-size: cover;
  background-position: center;
  background-repeat: no-repeat;
}

.login-card {
  background: rgba(255, 255, 255, 0.93) !important;
  backdrop-filter: blur(8px);
  -webkit-backdrop-filter: blur(8px);
  border-radius: 14px !important;
  border-top: 4px solid #d59f0f;
  box-shadow: 0 22px 55px rgba(0, 12, 34, 0.42) !important;
}

.login-badge {
  display: inline-block;
  padding: 4px 12px;
  font-size: 0.72rem;
  font-weight: 700;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: #002b7a;
  background: rgba(0, 43, 122, 0.08);
  border: 1px solid rgba(0, 43, 122, 0.18);
  border-radius: 999px;
  margin-bottom: 12px;
}

.login-title {
  color: #001f5b;
  letter-spacing: -0.02em;
}

.login-subtitle {
  color: #475569;
  opacity: 1;
}

.login-btn {
  background-color: #002b7a !important;
  color: #ffffff !important;
  border-radius: 8px;
  letter-spacing: 0.06em;
  transition: transform 0.2s ease, background-color 0.2s ease, box-shadow 0.2s ease;
}

.login-btn:hover {
  background-color: #001b4d !important;
  transform: translateY(-1px);
  box-shadow: 0 8px 20px rgba(0, 43, 122, 0.35) !important;
}

.custom-link {
  color: #002b7a;
  font-size: 0.9rem;
  font-weight: 600;
  text-decoration: none;
}

.custom-link:hover {
  text-decoration: underline;
}
</style>
