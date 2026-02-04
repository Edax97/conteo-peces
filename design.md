# Dependencias
- opencv-contrib

# Detección de pez
- En condiciones de luz ideales, se aplicará un filtro binario para diferenciar los peces del fondo.
- Reconocimiento de silueta (pez).

# Seguimiento de elementos
- Seguirá al elemento individual (silueta)
- Entra al campo de vision A1 -> add LISTA_SILUETAS
- Se hace seguimiento (An -- > A1) -> nada
- No se ubica en el campo de vision -> remove LISTA_SILUETAS; CUENTA++

# Multifunción
- Especie a contar
- Iniciar cuenta
- ...
- Finalizar cuenta