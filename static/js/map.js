// initialize map
var map = L.map('map').setView([21.1458, 79.0882], 13);
var drawnItems = new L.FeatureGroup();
map.addLayer(drawnItems);

// add tile layer
L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
    attribution: '&copy; OpenStreetMap contributors'
}).addTo(map);

// add draw control
var drawControl = new L.Control.Draw({
    edit: { featureGroup: drawnItems },
    draw: { polygon: true, polyline: false, rectangle: false, circle: false, marker: false }
});
map.addControl(drawControl);

// handle polygon draw
map.on('draw:created', function (e) {
    const layer = e.layer;
    drawnItems.addLayer(layer);

    // optional: show the polygon outline
    L.polygon(layer.getLatLngs()[0], { color: "blue", fillOpacity: 0.1 }).addTo(map);

    // convert polygon to coordinates string
    const coords = layer.getLatLngs()[0]
        .map(p => `${p.lat} ${p.lng}`)
        .join(" ");

    // send to backend
    fetch("/analyze_polygon", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ polygon: coords })
    })
    .then(res => res.json())
    .then(data => {
        drawClusters(data);
    });
});

// drawClusters function: draw colored circles for filtered cities
function drawClusters(results) {
    results.forEach(result => {
        let color =
            result.level === "red" ? "red" :
            result.level === "yellow" ? "orange" :
            "green";

        L.circle([result.lat, result.lng], {   // use city coordinates
            radius: 800,
            color: color,
            fillOpacity: 0.4
        }).addTo(map);
    });
}

