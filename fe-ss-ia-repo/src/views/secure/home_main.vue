<template>
  <v-container fluid class="pa-0 fill-height full-screen-fix">
    <v-sheet
      class="hero-section fill-height"
      color="transparent"
      min-height="100vh"
      elevation="0"
    >
      <div class="hero-left-wrapper">
        <div class="institutional-card text-left">
          <!-- Etiqueta institucional -->
          <div class="institutional-badge mb-4">
            UNAM · FES Cuautitlán
          </div>

          <!-- Título principal -->
          <h1 class="hero-title mb-3">
            Repositorio Digital
            <br />
            FESC
          </h1>

          <!-- Línea de acento dorada -->
          <div class="gold-divider mb-5"></div>

          <!-- Subtítulo -->
          <h2 class="hero-subtitle mb-5">
            Inteligencia Artificial &amp; Servicio Social
          </h2>

          <!-- Descripción -->
          <p class="hero-description mb-8">
            Explora y gestiona proyectos de vanguardia en Inteligencia Artificial y reportes de
            Servicio Social de la comunidad FESC. Conecta el conocimiento académico con la
            solución de problemas reales.
          </p>

          <!-- Botón de acción -->
          <div class="cta-buttons d-flex justify-start align-center">
            <v-btn
              large
              to="/buscador"
              elevation="2"
              class="btn-primary-unam px-8 font-weight-bold"
            >
              <v-icon left>mdi-magnify</v-icon>
              Explorar Proyectos
            </v-btn>
          </div>
        </div>
      </div>
    </v-sheet>
  </v-container>
</template>

<script>
export default {
  name: 'HomeView',
};
</script>

<style scoped>
/* Ajuste para cubrir toda la pantalla */
.full-screen-fix {
  width: 100vw !important;
  max-width: 100vw !important;
  min-height: 100vh !important;
  margin: 0 !important;
  padding: 0 !important;
  overflow: hidden;
}

/* Fondo con la imagen del Centro de Cómputo */
.hero-section {
  position: relative;
  display: flex;
  align-items: center;
  justify-content: flex-start;
  width: 100%;
  min-height: 100vh;
  background-image: url('~@/assets/fondo.jpeg');
  background-size: cover;
  background-position: center;
  background-repeat: no-repeat;
}

/* Contenedor que centra verticalmente y ancla a la izquierda */
.hero-left-wrapper {
  width: 100%;
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: flex-start;
  padding: 32px 24px 32px 64px;
  box-sizing: border-box;
}

/* Tarjeta centrada a la izquierda con blanco translúcido */
.institutional-card {
  width: 100%;
  max-width: 560px;
  padding: 40px 36px;
  background: #ffffff;
  border-radius: 14px;
  border: 1px solid rgba(0, 43, 122, 0.12);
  border-left: 5px solid #d59f0f;
  box-shadow: 0 20px 50px rgba(0, 15, 45, 0.35);
  z-index: 1;
}

/* Etiqueta superior */
.institutional-badge {
  display: inline-block;
  padding: 5px 16px;
  font-size: 0.78rem;
  font-weight: 700;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: #001f5b;
  background-color: rgba(255, 255, 255, 0.75);
  border: 1px solid rgba(0, 43, 122, 0.25);
  border-radius: 50px;
}

/* Tipografía principal */
.hero-title {
  font-size: clamp(2rem, 4vw, 3rem);
  font-weight: 900;
  line-height: 1.12;
  color: #001640;
  letter-spacing: -0.02em;
}

/* Separador dorado alineado a la izquierda */
.gold-divider {
  width: 68px;
  height: 4px;
  margin-left: 0;
  background: linear-gradient(90deg, #b8860b, #d59f0f, #b8860b);
  border-radius: 2px;
}

/* Subtítulo */
.hero-subtitle {
  font-size: clamp(1.1rem, 2vw, 1.4rem);
  font-weight: 600;
  color: #0f172a;
}

/* Párrafo descriptivo */
.hero-description {
  font-size: 1rem;
  line-height: 1.65;
  color: #1e293b;
  font-weight: 500;
}

/* Botón institucional */
.btn-primary-unam {
  background-color: #002b7a !important;
  color: #ffffff !important;
  letter-spacing: 0.05em;
  border-radius: 8px;
  height: 48px !important;
  transition: transform 0.2s ease, background-color 0.2s ease, box-shadow 0.2s ease;
}

.btn-primary-unam:hover {
  background-color: #001f5b !important;
  transform: translateY(-2px);
  box-shadow: 0 8px 20px rgba(0, 43, 122, 0.35) !important;
}

/* Ajustes para pantallas pequeñas */
@media (max-width: 959px) {
  .hero-left-wrapper {
    justify-content: center;
    padding: 24px 16px;
  }
}

@media (max-width: 600px) {
  .institutional-card {
    padding: 32px 24px;
  }
}
</style>