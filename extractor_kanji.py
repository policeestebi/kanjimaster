import requests
import json
import time

def obtener_datos_kanji():
    niveles = ["jlpt-5", "jlpt-4", "jlpt-3"]
    base_url = "https://kanjiapi.dev/v1/kanji/"
    resultado_final = []

    for nivel in niveles:
        print(f"--- Extrayendo nivel {nivel.upper()} ---")
        # 1. Obtener la lista de kanjis para ese nivel
        lista_respuesta = requests.get(f"{base_url}{nivel}")
        if lista_respuesta.status_code != 200:
            print(f"Error al obtener nivel {nivel}")
            continue
            
        lista_kanjis = lista_respuesta.json()
        
        # Limitamos para no saturar el API en la prueba, 
        # puedes quitar el [:50] para traer los 650+ kanjis completos
        for kanji in lista_kanjis:
            try:
                # 2. Obtener detalles de cada kanji
                detalle_resp = requests.get(f"{base_url}{kanji}")
                d = detalle_resp.json()
                
                # 3. Formatear para tu sitio web
                kanji_obj = {
                    "nivel": nivel.upper(),
                    "kanji": d['kanji'],
                    "significado": ", ".join(d['meanings'][:10]), # Primeros 3 significados
                    "heisig": d.get('heisig_en', "N/A"),
                    "lectura": f"ON: {', '.join(d['on_readings'])} / KUN: {', '.join(d['kun_readings'])}",
                    "historia": f"Imagina una historia uniendo estos elementos con la palabra clave '{d.get('heisig_en', 'principal')}'.",
                    "palabras": [],
                    "link": f"https://jisho.org/search/{d['kanji']}%20%23kanji",
                    "kanjiAlive": f"https://app.kanjialive.com/{d['kanji']}",
                    "grupo": "General"
                }
                
                resultado_final.append(kanji_obj)
                print(f"Procesado: {d['kanji']}")
                
                # Pequeña pausa para ser respetuosos con el servidor
                time.sleep(0.1) 
                
            except Exception as e:
                print(f"Error procesando {kanji}: {e}")

    # 4. Guardar el archivo JSON
    with open('kanjis.json', 'w', encoding='utf-8') as f:
        json.dump(resultado_final, f, ensure_ascii=False, indent=2)
    
    print(f"\n¡Listo! Se han guardado {len(resultado_final)} kanjis en 'kanjis.json'")

if __name__ == "__main__":
    obtener_datos_kanji()