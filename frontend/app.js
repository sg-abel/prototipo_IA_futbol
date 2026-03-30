function formatearPartidos(partidos) {
    return partidos.split(";").map(p => {
        let icono = "➖";

        if (p.includes("1-0") || p.includes("2-1") || p.includes("3-0") || p.includes("4-0")) {
            icono = "✅";
        } else if (p.includes("0-4") || p.includes("1-2")) {
            icono = "❌";
        }

        return `<div class="partido">${icono} ${p}</div>`;
    }).join("");
}

async function predecir() {
    const equipoA = document.getElementById("equipo_a").value;
    const equipoB = document.getElementById("equipo_b").value;

    const url = `http://127.0.0.1:8000/predict?equipo_a=${equipoA}&equipo_b=${equipoB}`;

    const response = await fetch(url);
    const data = await response.json();

    let clase = "empate";

    if (data.resultado.includes(equipoA)) {
        clase = "gana";
    } else if (data.resultado.includes(equipoB)) {
        clase = "pierde";
    }

    let prob = (data.probabilidad * 100).toFixed(0);

    document.getElementById("resultado").innerHTML = `
        <div class="resultado-box ${clase}">
            <h3>⚔️ ${equipoA} vs ${equipoB}</h3>
            <p><strong>${data.resultado}</strong></p>

            <div class="barra">
                <div class="barra-fill" style="width:${prob}%">
                    ${prob}%
                </div>
            </div>

            <h4>📊 Últimos partidos ${equipoA}</h4>
            ${formatearPartidos(data.ultimos_a)}

            <h4>📊 Últimos partidos ${equipoB}</h4>
            ${formatearPartidos(data.ultimos_b)}
        </div>
    `;
}