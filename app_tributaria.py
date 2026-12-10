tab1, tab2, tab3 = st.tabs(["📊 1. Base de Control (Sheets)", "⚡ 2. Automatización de Avisos", "🤖 3. Agente de Consulta IA"])

with tab1:
    st.subheader("Obligaciones Tributarias Validadas")
    st.dataframe(df_obl, use_container_width=True)

with tab2:
    st.subheader("Flujo Automatizado de Recordatorios a Tesorería")
    if st.button("▶️ Ejecutar Automatización (Generar Borradores)"):
        avisos_generados = []
        for idx, row in df_obl.iterrows():
            if row["estado"] == "PENDIENTE_AVISO":
                texto_aviso = generar_borrador_aviso(row, api_key_input)
                st.session_state.df_obl.at[idx, "estado"] = "BORRADOR_PENDIENTE"
                avisos_generados.append({"ID": row["id_obligacion"], "Impuesto": row["impuesto_form"], "Borrador IA": texto_aviso})
        if avisos_generados:
            st.success(f"Se procesaron {len(avisos_generados)} obligaciones y se actualizaron a BORRADOR_PENDIENTE.")
            st.table(pd.DataFrame(avisos_generados))
        else:
            st.warning("No hay filas nuevas en estado PENDIENTE_AVISO.")

with tab3:
    st.subheader("Consulta Operativa (Solo Lectura)")
    pregunta_usuario = st.text_input("Escribe tu consulta (Ej. ¿Cuántos pagos siguen sin boleta? / Estado de TRIB-012 / Cambia TRIB-012 a APROBADO):")
    if st.button("Consultar Agente") and pregunta_usuario:
        respuesta = responder_consulta_agente(pregunta_usuario, st.session_state.df_obl, df_av)
        st.markdown(respuesta)
