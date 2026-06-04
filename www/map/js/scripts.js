var adding = false
var coordinates = []

map.on("click", e => {
    var lat = e.latlng.lat;
    var lng = e.latlng.lng;
    if (adding) { coordinates.push([lng, lat]) }
})

