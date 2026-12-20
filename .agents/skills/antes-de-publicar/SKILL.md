---
name: antes-de-publicar
description: Revisión de seguridad de una app o web antes de publicarla o de cobrar con ella (Klipsale, apps con Supabase, webs con pagos o login). Úsala cuando Henry diga "voy a publicar", "antes de subir", "revisa la seguridad", "está lista para producción", "que no me hackeen", "lanzamiento", o antes de activar pagos reales.
---

# Antes de publicar: revisión de seguridad

Idea tomada de una lista de 20 puntos de @juanaia_ (Instagram, 2026-12). Para el detalle de cada tema
usa `agent-skills:security-and-hardening`; para revisar un cambio concreto, `security-review`.

## Cómo se hace
1. Lee el proyecto y marca cada punto: **OK** (con archivo:línea como prueba), **FALTA** o **NO APLICA**.
   No marques OK sin haberlo visto en el código o probado.
2. Arregla los FALTA que sean pequeños; los grandes, propónlos a Henry con su riesgo.
3. Termina con el punto 20 (intentar romperla) y entrega la tabla.

## Lista
**Datos y permisos**
1. RLS activado en cada tabla de Supabase/Postgres (o filtro por dueño en cada consulta, p. ej. `shop` en Prisma).
2. Cambiar el ID en la URL o en la API no deja ver datos de otra persona o tienda (probarlo de verdad).
3. Un usuario no puede volverse admin enviando un campo extra (`role`, `isAdmin`) en un formulario o API.
4. Permisos mínimos para agentes, tokens de API y scopes de Shopify.
5. Acciones de borrar piden confirmación y, si se puede, son recuperables.

**Dinero**
6. Tope de gasto o límite de uso en cada API de pago (IA, SMS, WhatsApp) y alertas de facturación.
7. El precio y el total se calculan en el servidor; nunca se confía en el que manda el navegador.
8. Los webhooks de pago verifican la firma (Shopify HMAC, Stripe, Wompi, etc.).
9. Cada cupón o código sirve una sola vez (restricción única en la base de datos, no solo en el código).

**Secretos y código**
10. No hay claves en el historial de Git (`gitleaks detect` o `git log -p | grep -iE "key|secret|token"`). Si hubo, rotarlas.
11. Cada paquete de `package.json` existe y es el oficial (la IA a veces inventa nombres).
12. Sin source maps públicos en producción.
13. Una clave trampa (canary token) que avise si alguien la usa.

**Cuentas y sesiones**
14. Los links privados (descargas, invitaciones, reset) caducan.
15. El login y "olvidé mi clave" no revelan qué correos están registrados.
16. Cambiar la clave cierra las demás sesiones.

**Registros e IA**
17. Los logs no guardan datos personales, tokens ni pagos.
18. Si la app lee archivos o textos de usuarios con IA, ignora instrucciones ocultas en ellos (prompt injection).
19. Alertas cuando pase algo raro: muchos errores, picos de gasto, logins fallidos.

**Prueba final**
20. Intenta romperla como atacante (IDs ajenos, precios cambiados, webhooks falsos, cupones repetidos) y reporta qué funcionó.
