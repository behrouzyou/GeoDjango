
document.addEventListener('DOMContentLoaded', init);

let map;

function init() {
    // Initialize map
    map = L.map('map').setView([35.6892, 51.3890], 12);

    // OpenStreetMap tiles
    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
        subdomains: 'abc',
        maxZoom: 19,
        attribution: '&copy; OpenStreetMap contributors'
    }).addTo(map);

    // Fetch places
   
}


const fetchGetRequest = async (url, func) => {
    try {
        let allFeatures = [];
        let nextUrl = url;

        while (nextUrl) {
            const response = await fetch(nextUrl);

            if (!response.ok) {
                throw new Error(`HTTP Error: ${response.status}`);
            }

            const json = await response.json();

            allFeatures.push(...json.results.features);

            nextUrl = json.next;
        }

        const geoJSON = {
            type: 'FeatureCollection',
            features: allFeatures
        };

        func(geoJSON);

    } catch (error) {
        console.error('Error:', error);
    }
};
const pointstyle={
    color:'black',
    radius:5,
    stroke:true,
    weight:2,
    opacity:1,
    fillColor:'green',
    fillOpacity:0.5

}
const selectedPointStyle={
    color:'black',
    radius:5,
    stroke:true,
    weight:2,
    opacity:1,
    fillColor:'white',
    fillOpacity:0.5

}

const placeImageElement = document.getElementById('placeimage');
const menuTitleElement = document.getElementById('menu_title');
const menuTextElement = document.getElementById('menu_text');

const addAllPlacesToMap = (json) => {

    let noImageAvailable = './media/place_images/sample.jpg';

    const places = L.geoJSON(json, {
        onEachFeature: (feature, layer) => {
            layer.bindPopup(
                feature.properties.place_name
            );
        },

        pointToLayer: (feature, latlng) => {
            return L.circleMarker(latlng, pointstyle);
        }
    }).addTo(map);

    let lastClicked = null;

    places.on('click', (event) => {

        if (lastClicked === event.layer) {
            places.resetStyle(lastClicked);
            lastClicked = null;
            return;
        }

        if (lastClicked) {
            places.resetStyle(lastClicked);
        }

        lastClicked = event.layer;
        event.layer.setStyle(selectedPointStyle);

        // Get clicked feature properties
        const properties = event.layer.feature.properties;

        // Update image
        placeImageElement.src = properties.image || noImageAvailable;

        // Update title and description
        menuTitleElement.innerHTML = properties.place_name;
        menuTextElement.innerHTML = properties.description;

    });

    if (places.getLayers().length) {
        map.fitBounds(places.getBounds());
    }
};

fetchGetRequest('/api/v1/places/', addAllPlacesToMap);
