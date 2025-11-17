# Proyecto Flask simple  
Para este proyecto, se buscó implementar un CRUD muy simple con base en postgres. A grandes rasgos, se utiliza un sistema de autenticación simple donde:  
1. Si eres admin, puedes agregar registros de usuarios (nombres y correos).  
2. Si no eres admin, puedes visualizar los registros de usuarios (nombres y corros) sin posibilidad de edición.
Ambos roles cuentan con la posibilidad de descargar un csv del listado de registros de usuarios.  

### Librerías a destacar  
- Flask (framework para aplicaciones web).  
- psycopg2 (Para postgres).  
- werkzeug (Para el hasheo en el auth).

### Consideraciones  
**Estos registros de usuarios no tienen absolutamente nada que ver con el sistema de autenticación.**  
**El sistema de autenticación considera crear manualmente los usuarios. Se puede usar la siguiente referencia de lo que debe ser creado**  

1. Sistema de autenticación simple  

| Campo             | Tipo         | Restricciones            | Descripción                             |
| ----------------- | ------------ | ------------------------ | --------------------------------------- |
| **id**            | SERIAL       | PRIMARY KEY              | Identificador único del usuario         |
| **username**      | VARCHAR(100) | UNIQUE, NOT NULL         | Nombre de usuario para iniciar sesión   |
| **password_hash** | TEXT         | NOT NULL                 | Hash seguro de la contraseña            |
| **role**          | VARCHAR(50)  | NOT NULL, DEFAULT 'user' | Rol del usuario (`admin`, `user`, etc.) |


2. Registro de usuarios que manejará el admin o visualizará el user  

| Campo      | Tipo         | Restricciones | Descripción                    |
| ---------- | ------------ | ------------- | ------------------------------ |
| **id**     | SERIAL       | PRIMARY KEY   | Identificador único            |
| **nombre** | VARCHAR(200) | NOT NULL      | Nombre del usuario             |
| **correo** | VARCHAR(200) | NOT NULL      | Correo electrónico del usuario |

