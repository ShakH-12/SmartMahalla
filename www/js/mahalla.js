const createMahalla = (rayon_id, mahalleName, mahalleDescription, staff) => {
    fetch(burl + "/api/mahalla/", {
        method: "POST",
        headers: {"Content-Type": "application/json", "Authorization": `Bearer ${access}`},
        body: JSON.stringify({rayon_id: rayon_id, name: mahalleName, staff: staff, description: mahalleDescription})
    })
        .then(res => res.json())
        .then(data => {
            console.log("createMahalla: ", data)
            if (!data.id) {
                if (data.detail) { alert(data.detail) }
                if (data.rayon_id) { alert(data.rayon_id) }
                if (data.name) { alert(data.name) }
                if (data.description) { alert(data.description) }
            } else {
                console.log(data)
            }
        })
}