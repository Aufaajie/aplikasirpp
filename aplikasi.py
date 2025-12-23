import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


@app.route("/", methods=["GET", "POST"])
def index():
    result = ""

    if request.method == "POST":
        topik = request.form["topik"]
        kelas = request.form["kelas"]
        cp = request.form["cp"]

        prompt = f"""
        Buatkan RPP Kurikulum Merdeka dengan struktur berikut:

        - Topik: {topik}
        - Kelas: {kelas}
        - CP/ATP: {cp}

        Format Output:
        1. Tujuan Pembelajaran
        2. Materi Ajar
        3. Langkah Pembelajaran (Pendahuluan, Inti, Penutup)
        4. Diferensiasi (Konten, Proses, Produk)
        5. Penilaian (Rubrik)
        """

        response = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[{"role": "user", "content": prompt}]
        )

        result = response.choices[0].message.content

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)

