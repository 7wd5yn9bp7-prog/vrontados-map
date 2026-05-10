import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace InfoWindow
content = re.sub(
    r'const infoWindow = new google\.maps\.InfoWindow\(\{[\s\S]*?\}\);',
    '''const infoContent = document.createElement('div');
                infoContent.className = 'info-window';
                const title = document.createElement('h3'); title.textContent = place.name;
                const desc = document.createElement('p'); desc.textContent = place.description;
                const actions = document.createElement('div'); actions.className = 'card-actions';
                const svBtn = document.createElement('button'); svBtn.className = 'street-view-btn'; svBtn.textContent = '🏙️ Street View'; svBtn.onclick = () => openStreetView(place.lat, place.lng);
                actions.append(svBtn);
                infoContent.append(title, desc, actions);

                const infoWindow = new google.maps.InfoWindow({
                    content: infoContent
                });''',
    content
)

# Replace renderGalleryCards
content = re.sub(
    r'card\.innerHTML = `[\s\S]*?`;\s*container\.appendChild\(card\);',
    '''const title = document.createElement('h3'); title.textContent = place.name;
                const desc = document.createElement('p'); desc.textContent = place.description;
                const distDiv = document.createElement('div'); distDiv.className = 'place-distance'; distDiv.textContent = `📍 ~${formatDistance(dist)} από το κέντρο`;
                const actions = document.createElement('div'); actions.className = 'card-actions';
                const mapBtn = document.createElement('button'); mapBtn.className = 'map-view-btn'; mapBtn.textContent = '📍 Δείτε στον Χάρτη'; mapBtn.onclick = () => showOnMap(index);
                const svBtn = document.createElement('button'); svBtn.className = 'street-view-btn'; svBtn.textContent = '🏙️ Street View'; svBtn.onclick = () => openStreetView(place.lat, place.lng);
                actions.append(mapBtn, svBtn);
                card.append(title, desc, distDiv, actions);
                container.appendChild(card);''',
    content
)

# Replace renderPlaceCards
content = re.sub(
    r'card\.innerHTML = `[\s\S]*?`;\s*card\.addEventListener\(\'click\',',
    '''const numDiv = document.createElement('div'); numDiv.className = 'place-number'; numDiv.textContent = index + 1;
                const title = document.createElement('h3'); title.textContent = place.name;
                const desc = document.createElement('p'); desc.textContent = place.description;
                const distDiv = document.createElement('div'); distDiv.className = 'place-distance'; distDiv.textContent = `📍 ~${formatDistance(dist)} από το κέντρο`;
                const actions = document.createElement('div'); actions.className = 'card-actions';
                const svBtn = document.createElement('button'); svBtn.className = 'street-view-btn'; svBtn.textContent = '🏙️ Street View'; svBtn.onclick = (e) => { e.stopPropagation(); openStreetView(place.lat, place.lng); };
                actions.append(svBtn);
                card.append(numDiv, title, desc, distDiv, actions);

                card.addEventListener('click', ''',
    content
)

with open('index_test.html', 'w', encoding='utf-8') as f:
    f.write(content)
