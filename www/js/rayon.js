const initRayonsToPage = listBox => {
    listBox.innerHTML = ""
    fetch(burl + "/api/rayon/", {
        method: "GET",
        headers: {"Content-Type": "application/json", "Authorization": `Bearer ${access}`}
    })
        .then(res => res.json())
        .then(data => {
            console.log("initRayonsToPage: ", data)
            for (let i of data.results) {
                listBox.innerHTML += `
                <div class="rayon">
                    <div class="title">${i.name}</div>
                    <div class="footer">Ashiw</div>
                </div>
                `
            }
        })
}

const initChart = ctxBox => {

    fetch(burl + "/api/rayon/", {
        method: "GET",
        headers: {"Content-Type": "application/json", "Authorization": `Bearer ${access}`}
    })
        .then(res => res.json())
        .then(rayons => {
            fetch(burl + "/api/mahalla/", {
                method: "GET",
                headers: {"Content-Type": "application/json", "Authorization": `Bearer ${access}`}
            })
                .then(res => res.json())
                .then(mahalla => {
                    console.log("Rayons: ", rayons)
                    console.log("Mahalla: ", mahalla)

                    new Chart(ctxBox, {
                        type: "bar", // line, bar, doughnut
                        data: {
                            labels: ["Rayon", "Mahalle", "uliwma"],
                            datasets: [{
                                label: "Rayonlar ham Mahalleler",
                                data: [rayons.count, mahalla.count, rayons.count + mahalla.count],
                            }]
                        }
                    })
                })
        })
}