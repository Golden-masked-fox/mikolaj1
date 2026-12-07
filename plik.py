import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

# Konfiguracja strony i nagłówek w Streamlit
st.title("Święty Mikołaj w Streamlit 🎅")
st.write("Ten wykres został wygenerowany za pomocą Matplotlib i osadzony w aplikacji webowej.")

# Tworzenie figury i osi oraz ustawienie świątecznego tła
fig, ax = plt.subplots(figsize=(6, 8))
ax.set_facecolor('#1a2634') # Ciemnoniebieskie, zimowe tło
fig.patch.set_facecolor('#1a2634')

# Funkcja rysująca padające płatki śniegu
def draw_snow():
    np.random.seed(42)
    x = np.random.uniform(0, 10, 50)
    y = np.random.uniform(0, 10, 50)
    sizes = np.random.uniform(10, 50, 50)
    ax.scatter(x, y, s=sizes, color='white', alpha=0.8, edgecolor='none')

draw_snow()

# --- TUŁÓW I PŁASZCZ (Czerwony strój) ---
body = patches.Polygon([[3.5, 1], [6.5, 1], [6, 4.5], [4, 4.5]], color='#d92b2b')
ax.add_patch(body)

# Pasek Mikołaja
belt = patches.Rectangle((3.8, 2.2), 2.4, 0.4, color='black')
ax.add_patch(belt)
buckle = patches.Rectangle((4.8, 2.25), 0.4, 0.3, color='gold')
ax.add_patch(buckle)

# --- GŁOWA I BRODA ---
# Głowa (twarz)
face = patches.Circle((5, 5.3), 0.7, color='#ffdbac')
ax.add_patch(face)

# Broda
beard = patches.Polygon([[4.1, 5.3], [5.9, 5.3], [5, 3.8]], color='white')
ax.add_patch(beard)

# Oczy
eye1 = patches.Circle((4.8, 5.5), 0.08, color='black')
eye2 = patches.Circle((5.2, 5.5), 0.08, color='black')
ax.add_patch(eye1)
ax.add_patch(eye2)

# Nos
nose = patches.Circle((5, 5.3), 0.12, color='#ff9999')
ax.add_patch(nose)

# --- CZAPKA ---
# Pompon
pompon = patches.Circle((6.2, 6.9), 0.15, color='white')
ax.add_patch(pompon)

# Czapka (trójkąt)
hat = patches.Polygon([[4.3, 5.9], [5.7, 5.9], [6.1, 6.7]], color='#d92b2b')
ax.add_patch(hat)

# Białe futerko przy czapce
hat_trim = patches.Rectangle((4.2, 5.8), 1.6, 0.25, color='white')
ax.add_patch(hat_trim)

# --- WOREK PREZENTÓW ---
sack = patches.Circle((7.2, 2.2), 0.9, color='#8B4513')
ax.add_patch(sack)
sack_knot = patches.Rectangle((6.7, 2.9), 0.4, 0.2, color='#A0522D')
ax.add_patch(sack_knot)

# Konfiguracja osi
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.axis('off') # Ukrycie osi współrzędnych

# Zamiast plt.show() używamy st.pyplot(fig)
st.pyplot(fig)
