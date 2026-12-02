# WiFi de la casa (diagnóstico 2026-12-02)

- Plan contratado: 500 Mbps. Medido en el PC por WiFi (fast.com): **22 Mbps**.
- PC (HENRY-PC): tarjeta MediaTek Wi-Fi 6 MT7920 (soporta 5 GHz y WiFi 6) → el PC NO es el problema.
- Red FAMILIA_RODRIGUEZ: solo **2,4 GHz**, 802.11n, canal 11, uso del canal 72 %, RSSI −74 dBm (señal débil), enlace máx. 144 Mbps. No se ve red de 5 GHz.
- Router en 192.168.1.1, un solo equipo (tracert: primer salto 192.168.1.1, sin doble router). Puertos 80/443/8080 cerrados → el operador bloquea la administración; los cambios se piden al operador o por su app.
- Latencia al router 10–19 ms por WiFi (debería ser 1–3 ms) → confirma señal débil.
- Siguiente paso: llamar al operador y pedir activar 5 GHz o cambiar a router doble banda / WiFi 6; medir por cable para tener prueba. Si la señal sigue débil en 5 GHz: acercar router o poner mesh.
- Operador: **Movistar Colombia**. Canales: app **Mi Movistar** (reiniciar módem, prueba de velocidad, chat con asesor, agendar visita técnica), línea **01 8000 930 930 opción 2** (soporte hogar), **\*611** desde celular Movistar. WhatsApp 315 233 3333 aparece en sitios no oficiales: confirmar antes.
