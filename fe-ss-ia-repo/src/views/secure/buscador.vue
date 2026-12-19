<template>
  <div class="search-view-container">
    <h1>Buscador de Proyectos y Trabajos FESC</h1>
    <p class="description">
      Encuentra proyectos de IA, reportes de servicio social y documentos relevantes.
    </p>

    <div class="search-layout">
      <aside class="filters-panel">
        <h2>Filtros</h2>

        <div class="filter-group">
          <label for="ia-filter">Tipo de Inteligencia Artificial</label>
          <select id="ia-filter" v-model="filterIA" @change="performSearch">
            <option value="">Mostrar todos</option>
            <option value="Deep Learning">Deep Learning</option>
            <option value="Computer Vision">Visión Artificial</option>
            <option value="NLP">Procesamiento de Lenguaje Natural (NLP)</option>
            <option value="Generativa">IA Generativa</option>
          </select>
        </div>

        <div class="filter-group">
          <label for="year-filter">Año de Publicación</label>
          <input
            type="number"
            id="year-filter"
            v-model.number="filterYear"
            @keyup.enter="performSearch"
            placeholder="Ej. 2024"
          />
        </div>

        <button class="btn-clear" @click="clearFilters">Limpiar Filtros</button>
      </aside>

      <main class="results-area">
        <div class="search-controls">
          <input
            type="text"
            v-model="searchTerm"
            @input="performSearch"
            placeholder="Buscar por título, autor o palabra clave..."
            aria-label="Campo de búsqueda de proyectos"
          />
          <button @click="performSearch" :disabled="isLoading" class="btn-search">
            {{ isLoading ? 'Buscando...' : 'Buscar' }}
          </button>
        </div>

        <div v-if="filteredResults.length > 0" class="results-list">
          <h2>Resultados encontrados ({{ filteredResults.length }})</h2>

          <div v-for="project in filteredResults" :key="project.id" class="project-card">
            <h3>{{ project.title }}</h3>
            <p><strong>Autor(es):</strong> {{ project.authors }}</p>
            <p>
              <strong>Tipo de IA:</strong>
              <span class="tag">{{ project.ai_type || project.ia_type }}</span>
            </p>
            <p><strong>Año:</strong> {{ project.year }}</p>

            <router-link
              :to="{ name: 'ProjectDetail', params: { id: project.id } }"
              class="details-link"
            >
              Ver resumen completo →
            </router-link>
          </div>
        </div>

        <div v-else-if="!isLoading" class="no-results">
          <p>No se encontraron proyectos que coincidan con tu búsqueda.</p>
        </div>
      </main>
    </div>
  </div>
</template>

<script>
import { getAllProjects } from '@/services/projects-conect';

export default {
  name: 'fescia_buscador',
  data() {
    return {
      searchTerm: '',
      filterIA: '',
      filterYear: null,
      isLoading: false,
      searchPerformed: false,
      allProjects: [],
      filteredResults: [],
    };
  },
  async mounted() {
    await this.fetchProjects();
  },
  methods: {
    async fetchProjects() {
      this.isLoading = true;
      try {
        const projects = await getAllProjects();
        this.allProjects = Array.isArray(projects) ? projects : [];
        this.filteredResults = [...this.allProjects];
      } catch (error) {
        console.error('Error al cargar los proyectos: ', error.message);
        this.allProjects = [];
        this.filteredResults = [];
      } finally {
        this.isLoading = false;
      }
    },

    performSearch() {
      const term = (this.searchTerm || '').toLowerCase().trim();

      this.filteredResults = this.allProjects.filter((project) => {
        const title = (project.title || '').toLowerCase();
        const authors = (project.authors || '').toLowerCase();
        const aiType = project.ai_type || project.ia_type || '';

        const matchText = !term || title.includes(term) || authors.includes(term);
        const matchIA = this.filterIA === '' || aiType === this.filterIA;
        const matchYear = !this.filterYear || Number(project.year) === Number(this.filterYear);

        return matchText && matchIA && matchYear;
      });
    },

    clearFilters() {
      this.searchTerm = '';
      this.filterIA = '';
      this.filterYear = null;
      this.filteredResults = [...this.allProjects];
    },
  },
};
</script>

<style scoped>
.search-view-container {
  padding: 20px;
  color: #333;
  max-width: 1200px;
  margin: 0 auto;
}

.search-layout {
  display: flex;
  gap: 20px;
  margin-top: 30px;
}

.filters-panel {
  width: 280px;
  background: #f8f9fa;
  padding: 20px;
  border-radius: 8px;
  border: 1px solid #e9ecef;
  height: fit-content;
}

.filter-group {
  margin-bottom: 20px;
}

.filter-group label {
  display: block;
  margin-bottom: 8px;
  font-weight: bold;
  font-size: 0.9em;
}

.filter-group select,
.filter-group input {
  width: 100%;
  padding: 8px;
  border: 1px solid #ddd;
  border-radius: 4px;
}

.results-area {
  flex: 1;
}

.search-controls {
  display: flex;
  gap: 10px;
  margin-bottom: 25px;
}

.search-controls input {
  flex: 1;
  padding: 12px;
  border: 1px solid #ced4da;
  border-radius: 6px;
  font-size: 1rem;
}

.search-controls input:focus {
  outline: none;
  border-color: #002b7a;
  box-shadow: 0 0 0 3px rgba(0, 43, 122, 0.12);
}

.project-card {
  border: 1px solid #eee;
  padding: 20px;
  margin-bottom: 20px;
  border-radius: 10px;
  background: #fff;
  transition: transform 0.2s, box-shadow 0.2s;
}

.project-card:hover {
  transform: translateY(-3px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}

.tag {
  background: rgba(0, 43, 122, 0.1);
  color: #002b7a;
  padding: 4px 10px;
  border-radius: 4px;
  font-size: 0.85em;
  font-weight: bold;
}

.details-link {
  display: inline-block;
  margin-top: 15px;
  color: #002b7a;
  text-decoration: none;
  font-weight: bold;
}

.details-link:hover {
  text-decoration: underline;
}

/* Botón Buscar: secundario/institucional discreto */
.btn-search {
  background: #f4f7fb;
  color: #002b7a;
  border: 1.5px solid #002b7a;
  padding: 0 24px;
  border-radius: 6px;
  cursor: pointer;
  font-weight: 700;
  transition: background-color 0.2s ease, color 0.2s ease, border-color 0.2s ease;
}

.btn-search:hover:not(:disabled) {
  background: rgba(0, 43, 122, 0.08);
  border-color: #001845;
  color: #001845;
}

.btn-search:active:not(:disabled) {
  background: rgba(213, 159, 15, 0.16);
}

.btn-search:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.btn-clear {
  width: 100%;
  background: none;
  border: 1px solid #dee2e6;
  color: #6c757d;
  padding: 8px;
  border-radius: 4px;
  cursor: pointer;
  margin-top: 10px;
}

.btn-clear:hover {
  background: #e9ecef;
}

@media (max-width: 768px) {
  .search-layout {
    flex-direction: column;
  }

  .filters-panel {
    width: 100%;
  }
}
</style>