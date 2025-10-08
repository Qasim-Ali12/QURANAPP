import streamlit as st 
import requests 


st.set_page_config(page_title= "QURANWEBAPP",page_icon="📖")
st.title("QURAN APP 📖 ")
st.sidebar.title("Controls")
st.sidebar.write("Select a Surah ")

surah_list=requests.get("https://api.alquran.cloud/v1/surah").json()["data"]
surah_name=[f"{s["number"]}.{s["name"]}.{s["englishName"]}" for s in surah_list]

selected_surah= st.sidebar.selectbox("Choose a surah",surah_name)

selected_surah_num=int(selected_surah.split(".")[0])

search_keyword=st.sidebar.text_input("Surah keyword Search ")

show_Translation=st.sidebar.checkbox("Show Translation")
show_audio=st.sidebar.checkbox("Listen Recitaion")
Translation_choice=st.sidebar.selectbox("Choose Translation",["ur.qadri","ur.ahmedali","ur.jalandhry"])

recitation_url=f"https://api.alquran.cloud/v1/surah/{selected_surah_num}/ar.alafasy"

recitation_response=requests.get(recitation_url).json()

arbic_ayah=recitation_response["data"]["ayahs"]

if show_Translation:
    translation_url=f"https://api.alquran.cloud/v1/surah/{selected_surah_num}/{Translation_choice}"
    translation_response=requests.get(translation_url).json()
    translated_ayahs=translation_response["data"]["ayahs"]
else:
    translated_ayahs=[None]*len(arbic_ayah)
    
    
    
    
if search_keyword.strip():
    filter_ar=[]
    filter_tr=[]
    for i, ayah in enumerate(arbic_ayah):
        if search_keyword in ayah["text"]: 
            filter_ar.append(ayah)
            filter_tr.append(translated_ayahs[i])
    arbic_ayah=filter_ar
    translated_ayahs=filter_tr  
    
    
    
st.subheader(selected_surah)



for i, ayah in enumerate(arbic_ayah):
    st.markdown(f"*{ayah["numberInSurah"]}* -{ayah["text"]}  ")

    if show_audio:
        if 'audio' in ayah and ayah["audio"]:
            st.audio(ayah["audio"])
    
    if show_Translation and translated_ayahs[i]:
        st.success(translated_ayahs[i]["text"])



    
   



#st.markdown("### Developed by SMAS")                 
