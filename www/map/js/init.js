const map = L.map('map').setView([42.595880,59.537927], 15);
L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png').addTo(map);

var plots = JSON.parse(localStorage.getItem("plots") || {type: "FeatureCollection", features: []})
var onHover = (feature, layer) => {
    layer.on({
        click: () => { console.log(feature) }
    })
}

const geojson = L.geoJSON(plots, {
    style: feature => {
        switch (feature.properties.status) {
            case "empty": return {color: "white"}
            case "small": return {color: "blue"}
            case "medium": return {color: "yellow"}
            case "big": return {color: "red"}
        }
    },
    onEachFeature: onHover
}).addTo(map)

/*
type: "Feature"
properties: {}
geometry: {
    type: "Polygon"
    coordinates: []
}
*/