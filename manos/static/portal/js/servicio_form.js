document.addEventListener('DOMContentLoaded', function() {
  const selects = {};

  // Auxiliar para obtener el CSRF token
  function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
      const cookies = document.cookie.split(';');
      for (let i = 0; i < cookies.length; i++) {
        const cookie = cookies[i].trim();
        if (cookie.substring(0, name.length + 1) === (name + '=')) {
          cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
          break;
        }
      }
    }
    return cookieValue;
  }

  // Inicializar Tom Select para campos principales (Afiliado y Categoría)
  document.querySelectorAll('.tom-select').forEach(el => {
    selects[el.name] = new TomSelect(el, {
      create: false,
      sortField: { field: "text", order: "asc" }
    });
  });

  // Inicializar Tom Select para el campo Dependencia dentro del modal de Afiliado
  const quickDepSelect = new TomSelect('#id_quick_dependencia', {
    create: false,
    sortField: { field: "text", order: "asc" }
  });

  // --- Lógica para Modales Anidados (Stacking) ---
  // Bootstrap 5 no maneja perfectamente el scroll cuando cierras un modal encima de otro.
  const modalDependenciaEl = document.getElementById('modalDependencia');
  const modalAfiliadoEl = document.getElementById('modalAfiliado');

  modalDependenciaEl.addEventListener('hidden.bs.modal', function () {
    // Si el modal de Afiliado sigue abierto (clase 'show'), nos aseguramos de que el body
    // mantenga la clase 'modal-open' para que el scroll funcione correctamente.
    if (modalAfiliadoEl.classList.contains('show')) {
      document.body.classList.add('modal-open');
    }
  });

  // --- Manejo de Quick Create Dependencia (Nested Modal) ---
  const formDependencia = document.getElementById('quickDependenciaForm');
  if (formDependencia) {
    formDependencia.addEventListener('submit', function(e) {
      e.preventDefault();
      const formData = new FormData(formDependencia);
      fetch(formUrls.dependenciaQuickCreate, {
        method: 'POST',
        body: formData,
        headers: { 
          'X-Requested-With': 'XMLHttpRequest',
          'X-CSRFToken': getCookie('csrftoken')
        }
      })
      .then(response => response.json())
      .then(data => {
        if (data.id) {
          // Añadir y seleccionar en el TomSelect del modal de afiliado
          quickDepSelect.addOption({value: data.id, text: data.text});
          quickDepSelect.setValue(data.id);
          
          const modalDep = bootstrap.Modal.getInstance(modalDependenciaEl);
          modalDep.hide();
          formDependencia.reset();
        } else {
          document.getElementById('dependenciaErrors').innerHTML = `<div class="alert alert-danger small">${JSON.stringify(data.errors)}</div>`;
        }
      })
      .catch(error => console.error('Error:', error));
    });
  }

  // --- Manejo de Quick Create Afiliado ---
  const formAfiliado = document.getElementById('quickAfiliadoForm');
  if (formAfiliado) {
    formAfiliado.addEventListener('submit', function(e) {
      e.preventDefault();
      const formData = new FormData(formAfiliado);
      fetch(formUrls.afiliadoQuickCreate, {
        method: 'POST',
        body: formData,
        headers: { 
          'X-Requested-With': 'XMLHttpRequest',
          'X-CSRFToken': getCookie('csrftoken')
        }
      })
      .then(response => response.json())
      .then(data => {
        if (data.id) {
          // Añadir y seleccionar en el TomSelect principal de Afiliado
          selects['afiliado'].addOption({value: data.id, text: data.text});
          selects['afiliado'].setValue(data.id);
          
          const modalAf = bootstrap.Modal.getInstance(modalAfiliadoEl);
          modalAf.hide();
          formAfiliado.reset();
          quickDepSelect.clear();
        } else {
          document.getElementById('afiliadoErrors').innerHTML = `<div class="alert alert-danger small">${JSON.stringify(data.errors)}</div>`;
        }
      })
      .catch(error => console.error('Error:', error));
    });
  }

  // --- Manejo de Quick Create Categoría ---
  const formCategoria = document.getElementById('quickCategoriaForm');
  if (formCategoria) {
    formCategoria.addEventListener('submit', function(e) {
      e.preventDefault();
      const formData = new FormData(formCategoria);
      fetch(formUrls.categoriaQuickCreate, {
        method: 'POST',
        body: formData,
        headers: { 
          'X-Requested-With': 'XMLHttpRequest',
          'X-CSRFToken': getCookie('csrftoken')
        }
      })
      .then(response => response.json())
      .then(data => {
        if (data.id) {
          selects['categoria'].addOption({value: data.id, text: data.text});
          selects['categoria'].setValue(data.id);
          
          const modalCat = bootstrap.Modal.getInstance(document.getElementById('modalCategoria'));
          modalCat.hide();
          formCategoria.reset();
        } else {
          document.getElementById('categoriaErrors').innerHTML = `<div class="alert alert-danger small">${JSON.stringify(data.errors)}</div>`;
        }
      })
      .catch(error => console.error('Error:', error));
    });
  }
});
