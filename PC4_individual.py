# python -m venv .venv
# pip install Streamlit
# pip install streamlit_option_menu
# pip install streamlit.components.v1
# python -m streamlit hello
# python -m streamlit run PC4_individual.py

import streamlit as st
from streamlit_option_menu import option_menu
import streamlit.components.v1 as components

### Opción 1: Menú vertical
#with st.sidebar:
    #opciones = option_menu("Selecciona una sección: ",['Presentación', 'Experiencia', 'Gráficos'] , 
        #icons=['0-circle','1-circle', '2-circle'], menu_icon="filetype-py", default_index=0)

### Opción 2: Menú horizontal
opciones = option_menu(
    menu_title="Let's explore: ",
    options=['Presentación', 'Experiencia', 'Gráficos'], 
    icons=['chat-left-heart','ban-fill', 'balloon-heart'], 
    menu_icon="cast", default_index=0, orientation="horizontal")

if opciones == 'Presentación':
    st.markdown("<h1 style='text-align: center; font-size: 50 px; color: black'>The Girl Behind</h1>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    
    col1.image("foto blog.jpeg", caption='Antonella', width=300)

    texto = """
    Mi nombre es Antonella, soy de Lima y estudio Publicidad en la PUCP. Me gusta mucho todo lo relacionado con la moda, belleza, redes sociales y la creación de contenido.
    Elegí mi carrera porque me gusta que puedo ser creativa y conocer diferentes formas de comunicar ideas para conectar con las personas.
    En un futuro me encantaría poder desarrollar proyectos propios, trabajar con marcas, crear contenido y realizar todo lo que me apasiona.
    En mi tiempo libre suelo pasar tiempo con la gente que quiero, hacer planes divertidos, conocer nuevos lugares, disfrutar de las pequeñas cosas de la vida y siempre tener algo nuevo por hacer.
    """
    col2.markdown(f"<div style='text-align: justify; font-size: 15px;'>{texto}</div>", unsafe_allow_html=True)
    
elif  opciones == 'Experiencia':

    st.markdown("<h1 style='text-align: center; font-size: 50 px; color: black'> My Coding Diary </h1>", unsafe_allow_html=True)

    texto_3 = """
   Al principio, sinceramente me sentí bastante perdida. Me ha costado muchísimo aprender programación porque era algo nuevo
   para mí y muchas veces no entendía lo que estaba haciendo. Me sentía confundida, sobre todo cuando aparecían códigos, errores 
   o ejercicios que no sabía cómo resolver. Hubo momentos en los que me frustré porque sentía que no avanzaba, pero poco a poco 
   fui tratando de entenderlo y tener más paciencia en mi proceso.
   La programación me ha enseñado a tener más paciencia, a ser perseverante y sobre todo, a no rendirme cuando algo no me sale a la primera.
   También he aprendido que los problemas se pueden resolver paso a paso y que equivocarse es parte del proceso. 
   Me ha ayudado a desarrollar una forma mas lógica y estructurada de pensar.
   Lo que más me gusta de programar es que puedes crear cosas desde cero y encontrar muchas maneras de resolver un mismo problema. 
   Aunque todavía me cuesta bastante descubrir cómo unas cuantas líneas de código pueden convertirse en algo que funciona y que puede ser útil.
   En el futuro me gustaría poder aplicar la programación a proyectos relacionados con la publicidad y la comunicación. 
   Me gustaría desarrollar aplicaciones, plataformas digitales o herramientas que ayuden a las personas y que respondan a necesidades reales.
   Aprender programación considero que podrá complementar mucho en mi carrera y de esta manera me abrirá muchas oportunidades.
   """
    st.markdown(f"<div style='text-align: justify; font-size: 18px;'>{texto_3}</div>", unsafe_allow_html=True)
    
    # Formato YouTube
    st.subheader("🎥 Mi primer acercamiento a la programación")
    col1, col2, col3 = st.columns([1, 7, 1])

    with col2:  
        st.video("https://www.youtube.com/watch?v=a1_ip4VrLvM")

    
    st.subheader("🎥 Mis aprendizajes en programación")
    col1, col2, col3 = st.columns([1, 7, 1])

    with col2:  
        st.video("https://youtu.be/jbqsELWzYXo")
            
       
else:

    st.markdown("<h1 style='text-align: center;font-size: 50 px; color: black'>The Visual Edit</h1>", unsafe_allow_html=True)
    
    # Aquí debes poner tus 3 gráficos y tu mapa en la lista 
    # y aumentar la estructura condicional como sea necesaria
    graficos = ['Gráfico_1', 'Gráfico_2', "Gráfico_3", "Gráfico_4",'Mapa_1'] 
    grafico_seleccionado = st.selectbox('Selecciona un gráfico', graficos)
    
    if grafico_seleccionado == 'Gráfico_1':
        st.subheader("Gráfico 1: Nube de palabras que cuentan")
        texto_5 = """ 
        Para realizar el análisis del primer capítulo de Orgullo y prejuicio, decidí convertir todas las palabras a minúsculas. 
        También eliminé los signos de puntuación, como puntos, comas, guiones y signos de interrogación, ya que no eran necesarios 
        para el conteo de palabras.Por otro lado, seleccioné como stopwords los artículos, preposiciones, conjunciones y otras 
        palabras que aparecen frecuentemente, pero que no aportan información relevante para identificar los temas principales 
        del capítulo.De esta manera, las palabras con mayor frecuencia destacan visualmente en la nube y ayudan a identificar 
        los temas y conceptos más presentes en el texto. Finalmente, elegí un fondo crema y una paleta de tonos rosados y vino 
        para personalizar la presentación del gráfico, porque son colores que me gustan mucho.
        """
        st.markdown(f"<div style='text-align: justify; font-size: 18px;'>{texto_5}</div>", unsafe_allow_html=True)

        col1, col2, col3 = st.columns([1, 7, 1])
        with col2:
                st.image("nube.png", width=800)

    elif grafico_seleccionado == 'Gráfico_2':
        st.subheader("Gráfico 2: Histograma de goles")
        texto_6 = """
        Pude notar que Sociedad tuvo un mejor desempeño jugando como local, ya que lo más habitual fue anotar
        entre 2 y 3 goles por partido. En cambio, cuando jugó como visitante, recibió principalmente 1 gol. 
        Asimismo, solo en una ocasión logró mantener su arco en cero. Esto demuestra que el equipo tuvo una 
        mayor capacidad para anotar cuando jugó como local.
        """
        st.markdown(f"<div style='text-align: justify; font-size: 18px;'>{texto_6}</div>", unsafe_allow_html=True)
    
        col1, col2, col3 = st.columns([1, 7, 1])
        with col2:
            st.image("histograma.png", width=800)

    elif grafico_seleccionado == 'Gráfico_3':
        st.subheader("Gráfico 3: Resultados en porciones  ")
        texto_7 = """
        He podido notar que Sociedad consiguió 8 victorias jugando como local, lo que representa el 42.1 % 
        de sus partidos. También obtuvo 5 empates y 6 derrotas. Aunque las victorias fueron el resultado más frecuente,
        la diferencia con las derrotas fue pequeña, lo que demuestra que el equipo no mantuvo una regularidad en sus
        resultados cuando jugó como local.
        """
        st.markdown(f"<div style='text-align: justify; font-size: 18px;'>{texto_7}</div>", unsafe_allow_html=True)
    
        col1, col2, col3 = st.columns([1, 7, 1])
        with col2:
            st.image("pastel.png", width=800)

    elif grafico_seleccionado == 'Gráfico_4':
        st.subheader("Gráfico 4: Barras de una temporada intensa")
        texto_8 = """
        Al comparar los equipos, pude observar que Sociedad tiene un promedio de 3 tarjetas 
        amarillas por partido cuando juega como visitante, a diferencia de varios equipos que presentan 
        un promedio de 2 tarjetas. De esta manera, Sociedad se encuentra entre los equipos que reciben más 
        tarjetas amarillas cuando juegan fuera de casa.
        """
        st.markdown(f"<div style='text-align: justify; font-size: 18px;'>{texto_8}</div>", unsafe_allow_html=True)
    
        col1, col2, col3 = st.columns([1, 7, 1])
        with col2:
            st.image("barras.png", width=800)
    
    else:
        st.subheader("Mapa 1: El origen detrás de la pista")
        texto_9 = """
        En este trabajo logramos analizar la información de los pilotos Nico Rosberg y 
        Lewis Hamilton durante la temporada 2016 de Fórmula 1, utilizando Python y la base 
        de datos que se nos proporcionó. Pude calcular los puntajes totales de ambos pilotos y 
        crear un mapa interactivo con la librería Folium, en el que se representó información más
        específica, como sus ciudades de nacimiento.Además, incorporé marcadores personalizados con ventanas
        emergentes para mostrar sus fotografías, escuderías y puntajes. De esta manera, logramos combinar
        el análisis de datos con la representación geográfica, facilitando la visualización de información 
        detallada sobre ambos pilotos.
        """
        st.markdown(f"<div style='text-align: justify; font-size: 18px;'>{texto_9}</div>", unsafe_allow_html=True)
            
        with open("mapa.html", "r", encoding="utf-8") as mapa:
                html_content = mapa.read()
    
        components.html(html_content,height=600)
    
