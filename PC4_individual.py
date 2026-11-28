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
    Al principio, sinceramente, me sentí bastante perdida. La programación me ha costado muchísimo porque era algo 
    completamente nuevo para mí y hubo muchas veces en las que no entendía qué estaba haciendo o por qué aparecían 
    ciertos errores. Me sentía confundida y, en algunos momentos, hasta frustrada porque sentía que no avanzaba o 
    que simplemente no lograba entender los ejercicios. Sin embargo, poco a poco fui intentando tener más paciencia
    conmigo misma y entender que aprender algo nuevo toma tiempo. Creo que una de las cosas más importantes que me 
    ha enseñado la programación es a ser perseverante y a no rendirme cuando algo no me sale a la primera. También
    aprendí que muchas veces los problemas se resuelven paso a paso y que equivocarse es parte de todo este proceso.
    Incluso siento que ahora tengo una forma un poco más lógica y ordenada de pensar. Algo que sí me gusta de programar
    es que puedes crear cosas desde cero y encontrar diferentes maneras de llegar a una solución. Todavía me sorprende 
    cómo unas cuantas líneas de código pueden convertirse en algo que funciona y que puede ser útil. En un futuro, 
    me gustaría poder llevar todo lo aprendido a proyectos relacionados con la publicidad y la comunicación. Me encantaría 
    crear aplicaciones, plataformas digitales o herramientas que puedan ayudar a las personas y responder a necesidades
    reales. Siento que la programación puede complementar muchísimo mi carrera y darme oportunidades que quizás antes
    no había considerado. Finalmente, quiero agradecer a la profesora Luisa por su paciencia, dedicación y compromiso 
    con nuestra enseñanza durante todo este proceso. Gracias por acompañarnos, resolver nuestras dudas y motivarnos a 
    seguir aprendiendo, incluso cuando las cosas se nos hacían difíciles. También quiero agradecer al profesor de 
    Teoría por su tiempo y por darse el espacio de acompañarnos en nuestras clases durante el ciclo. Valoro mucho el 
    tiempo y la dedicación que han compartido con nosotros como salón y todo lo que ha formado parte de esta experiencia
    de aprendizaje.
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
    graficos = ['Nube de palabras', 'Histograma', "Gráfico circular", "Gráfico de barras",'Mapa'] 
    grafico_seleccionado = st.selectbox('Selecciona un gráfico', graficos)
    
    if grafico_seleccionado == 'Nube de palabras':
        st.subheader("Gráfico 1: Las palabras que cuentan una historia")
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

    elif grafico_seleccionado == 'Histograma':
        st.subheader("Gráfico 2: El desempeño de Sociedad en casa y de visita")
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

    elif grafico_seleccionado == 'Gráfico circular':
        st.subheader("Gráfico 3: Entre victorias y tropiezos")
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

    elif grafico_seleccionado == 'Gráfico de barras':
        st.subheader("Gráfico 4: Amarillas que hacen la diferencia")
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
    
