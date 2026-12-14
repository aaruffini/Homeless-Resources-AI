import json
import folium
from branca.element import Element, Figure
from folium.plugins import LocateControl

def generate_map():
    # 1. Create a base map occupying the top 88% of the screen
    fig = Figure(width="100%", height="88%")
    m = folium.Map(location=[43.1566, -77.6088], zoom_start=10)
    fig.add_child(m)
    # LocateControl(auto_start=True, zoom_start=10).add_to(m)

    with open("templates/ai_response.json", "r", encoding="utf-8") as file:
        data = json.load(file)

    for value in data["resources"]:
        website_link = (
            f'<a href="{value["website"]}" target="_blank">Website</a>'
            if value.get("website")
            else "No website listed"
        )
        popup_html = f"""
          <b>{value["name"]}</b><br>
          <i>{value["service"].replace('_', ' ').title()}</i><br>
          {value["address"]}, {value["town"]}<br>
          <b>Hours:</b> {value["hours"]}<br>
          {website_link}
        """

        folium.Marker(
            location=[value["lat"], value["long"]],
            popup=folium.Popup(popup_html, max_width=300),
            tooltip=value["name"],
            icon=folium.Icon(color="blue", icon="info-sign"),
        ).add_to(m)

        # Buffer areas
        folium.Circle(
            location=[value["lat"], value["long"]],
            radius=1500,
            color="#e65100",
            fill=True,
            fill_opacity=0.2,
            popup="1.0 km radius",
        ).add_to(m)

        resource_cords = (value["lat"], value["long"])

        folium.PolyLine(
            locations=[(43.1566, -77.6088), resource_cords],
            color="#0284c7",
        ).add_to(m)

    ai_message = data.get("supy_message", "No assistant message available.")

    bottom_bar_html = f"""
    <div style="
        position: fixed;
        bottom: 0;
        left: 0;
        width: 100%;
        height: 16vh;
        background-color: #FFFFFF;
        color: #000000;
        border-top: 3px solid #f0c5ee;
        padding: 10px 20px;
        box-sizing: border-box;
        display: flex;
        justify-content: space-between;
        align-items: stretch;
        gap: 20px;
        font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
        z-index: 9999;
        box-shadow: 0 -2px 10px rgba(0,0,0,0.25);
    ">
        <!-- Left Column: Supy AI Response -->
        <div style="flex: 1.2; overflow-y: auto; padding-right: 10px;">
            <strong style="color: #000000; font-size: 12px; text-transform: uppercase; letter-spacing: 0.5px;">
                Supy AI Response
            </strong>
            <p style="margin: 4px 0 0 0; font-size: 13.5px; line-height: 1.4;">
                {ai_message}
            </p>
        </div>

        <!-- Right Column: Scrollable Hotlines & Map Legend -->
        <div style="
            flex: 1;
            border-left: 1px solid #000000;
            padding-left: 18px;
            font-size: 12.5px;
            line-height: 1.45;
            overflow-y: auto;
        ">
            <div style="margin-bottom: 4px;">
                <span style="color: #000000c;">&#000000;</span> 1.5 km radius &nbsp;|&nbsp;
                <a href="https://www.cityofrochester.gov/homelessness-resources-rochester" target="_blank" style="color: #38bdf8; text-decoration: underline;">
                    City Homelessness Resources
                </a>
            </div>
            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 2px 12px; color: #000000;">
                <div><strong>911</strong> — Emergency Services</div>
                <div><strong>211</strong> — Information Services</div>
                <div><strong>988</strong> — Crisis Hotline</div>
                <div><a href="tel:5857536044" style="color: #000000;">585-753-6044</a> — Monroe County DHS</div>
                <div><a href="tel:5852717670" style="color: #000000;">585-271-7670</a> — Youth &amp; Young Adults</div>
                <div><a href="tel:5852227233" style="color: #000000;">585-222-SAFE (7233)</a> — Domestic Violence</div>
                <div><a href="tel:5855463700" style="color: #000000;">585-546-3700</a> — Housing Council Hotline</div>
                
                <form action="/search" method="POST">
                <input type="search" id="site-search" name="q" placeholder="Ask a question..." required />
                <button type="submit">Search</button>
                
    </script>
       
    </form>
                
                
            </div>
        </div>
    </div>
    
    
    """

    m.get_root().html.add_child(Element(bottom_bar_html))

    # 3. Save to an interactive HTML file
    m.save("templates/map.html")
    return m.get_root().render()

