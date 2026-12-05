import base64, os, subprocess

def u(n):
    p = f"img/{n}.jpg" if os.path.exists(f"img/{n}.jpg") else f"img/{n}.png"
    m = "jpeg" if p.endswith("jpg") else "png"
    return f"data:image/{m};base64," + base64.b64encode(open(p, "rb").read()).decode()

def im(n, alt="", cls=""):
    return f'<img class="{cls}" src="{u(n)}" alt="{alt}">'

def hd(r, l="BHARAT CONNECT · LONDON"):
    return f'<div class="hd"><span>{l}</span><span class="o">{r}</span></div>'

def ft(t, n):
    return f'<div class="ft"><i>{t}</i><b>{n}</b></div>'

FT1 = "Bharat Mahotsav London Feb - 2027"
LUM_HD = "LUMINARIES of BHARAT MAHOTSAV FESTIVALS"

def page(id, r, body, t=FT1, n="", bridge=False, l="BHARAT CONNECT · LONDON"):
    b = '<div class="bridge"></div>' if bridge else ''
    return f'<section class="page" id="{id}">{hd(r, l)}{body}{b}{ft(t, n)}</section>'

def h(t, o="", tag="h2"):
    return f'<{tag} class="h">{t}{" <em>" + o + "</em>" if o else ""}</{tag}><i class="bar"></i>'

def ppl(items, cols):
    s = f'<div class="ppl c{cols}">'
    for row in items:
        f, n, r = row[:3]
        y = row[3] if len(row) > 3 else ""
        yi = f'<i>{y}</i>' if y else ''
        s += f'<figure>{im(f, n)}<figcaption><b>{n}</b><span>{r}</span>{yi}</figcaption></figure>'
    return s + '</div>'

def lis(items, cls="sq"):
    return f'<ul class="{cls}">' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'

def card(f, l, n, r, y=""):
    yi = f'<i>{y}</i>' if y else ''
    return f'<figure class="card">{im(f, n)}<figcaption><small>{l}</small><b>{n}</b><span>{r}</span>{yi}</figcaption></figure>'

def mk(p, rows, start=0):
    return [(f"p{p:02d}_{i+start:02d}", *row) for i, row in enumerate(rows)]

P = []

# Page 1: Cover
P.append(f'<section class="cover" id="top">{im("p01_00", "Bharat Connect International Business Summit London 19–22 February 2027 — 50+ Startups", "bg")}<div class="bc"></div></section>')

# Page 2: Festival Itinerary
P.append(page("itinerary", "19–22 FEBRUARY 2027", f'''{h("Festival", "Itinerary", "h1")}
<div class="g2">
<div class="day"><div class="d">19<sup>th</sup><b>FEB 2027</b></div><h3>Introductory Meet &amp; Greet</h3><p>Moderated meet-and-greet session with brief opening remarks, followed by structured speed-networking.</p>{lis(["Meet &amp; Greet"])}</div>
<div class="day"><div class="d">21<sup>st</sup><b>FEB 2027</b></div><h3>Orientation for Startups – Leadership &amp; Entrepreneurship at Cambridge University</h3>{lis(["Welcome Note", "A session by Derek Jones, a Fellow of Lucy Cavendish College", "Lunch"])}</div>
<div class="day nv"><div class="d">20<sup>th</sup><b>FEB 2027</b></div><h3>Bharat Connect – Startup Showcase</h3>{lis(["Registration &amp; Morning Coffee Networking", "Opening Remarks &amp; Welcome Speech", "Keynote Address", "Panel Discussions", "Tea/Coffee Break", "Startup Pitch Showcase (Batch 1)", "Lunch", "Startup Pitch Showcase (Batch 2)", "Hi-Tea &amp; Refreshment Break", "Startup Pitch Showcase (Batch 3)", "<strong>Airwalks – Fashion Show</strong>"])}</div>
<div class="day"><div class="d">22<sup>nd</sup><b>FEB 2027</b></div><h3>Bharat Gaurav Sanman Felicitations &amp; Gala Dinner at House of Lords</h3><p>Meet &amp; greet to bring together thought leaders, entrepreneurs, investors, artists, cultural icons and global stakeholders to showcase India’s diverse legacy.</p>{lis(["Gala Dinner", "Felicitations"])}</div>
</div>
<div class="london-pair">{im("p02_westminster", "Palace of Westminster, London")}{im("p02_londoneye", "London Eye on the Thames")}</div>''', "Bharat Mahotsav Festivals LLP  |  London, Feb - 2027", "02", True))

# Page 3: About Bharat Mahotsav
P.append(page("about", "ABOUT", f'''{h("About Bharat Mahotsav", "", "h2")}
{im("bm_logo", "Bharat Mahotsav Festival of One India", "lg-bm")}
<p>Conceived and founded by Dr. Amitabh Shrivastav and Dr. Smita Shrivastav, Bharat Mahotsav – A Festival of One India is a visionary global initiative born out of their extensive international exposure, deep understanding of India's rich art, culture, heritage and traditions, and their shared commitment to presenting India's diverse identity on the world stage.</p>
<p>With their combined experience in cultural curation, international collaborations, institution building and the promotion of India's artistic and entrepreneurial ecosystem, the founders have envisioned Bharat Mahotsav as a distinguished global platform celebrating India's business, heritage, art, culture, textiles and fashion while creating meaningful international partnerships and economic opportunities.</p>
<p>The initiative has further been strengthened with the recent association of Mr. Vijay Tiwari, as a strategic partner and catalyst, bringing his professional expertise, extensive event management skills and executional experience to strengthen the planning, coordination and delivery of Bharat Mahotsav's national and international events.</p>
<p>Bharat Mahotsav brings together thought leaders, entrepreneurs, artists, cultural icons, academicians and industry leaders to showcase India's diverse legacy while fostering global collaborations. With a vision to position India as a hub of excellence across industries, it serves as a confluence of tradition and innovation through impactful initiatives such as Bharat Business Network, Fashion Days, Educon, Wordsmith Guild and Bharat Gaurav Samman.</p>
<p>By bridging the past with the future, Bharat Mahotsav seeks to strengthen India's global identity and influence, making it a landmark celebration of <b>One India, One Vision, One Future.</b></p>
<p>India, a land adorned with a kaleidoscope of festivals and fairs, resonates with a symphony of celebrations that dance through the tapestry of time. With festivities spanning every day of the year, it stands unparalleled as a testament to its vibrant spirit. These enchanting celebrations are woven with threads of joy, heritage and togetherness, reflecting the timeless cultural richness of the nation.</p>
<blockquote>“Bharat Mahotsav is where<br>Tradition meets Innovation,<br>Culture meets Commerce, and<br>The World meets India.”<br><b>One India. One Vision. One Future.</b></blockquote>
<small class="lab">CORE PLATFORMS</small>
{lis(["<b>Bharat Connect</b> — Business Summit · Startup Showcase — Aligned with Startup India, DPIIT", "<b>Bharat Gaurav Samman</b> — Felicitation", "<b>Airwalks by Swadeshi Parade</b> — Fashion Show - International &amp; Indian", "<b>Swadeshi Manch</b> — Cultural Show"])}''', "Bharat Mahotsav", "03", False, "BHARAT MAHOTSAV / LONDON / 2027"))

# Page 4: About DPIIT
P.append(page("dpiit", "ABOUT", f'''{h("About DPIIT", "", "h2")}
{im("dpiit_logo", "DPIIT Startup India", "lg-dpiit")}
<p>The Department for Promotion of Industry and Internal Trade (DPIIT), under the Ministry of Commerce and Industry, Government of India, plays a pivotal role in strengthening the country's industrial and entrepreneurial ecosystem. Through its flagship Startup India Initiative, launched on 16 January 2016, DPIIT aims to foster innovation, encourage entrepreneurship and transform India into a nation of job creators. Its efforts focus on nurturing emerging businesses, simplifying regulatory processes, facilitating access to funding, and creating an enabling environment for startups to develop innovative products, services and solutions.</p>
<p>DPIIT actively promotes startups by providing recognition and facilitating access to a wide range of government-backed benefits, including funding opportunities, tax incentives, intellectual property rights (IPR) support, mentorship, incubation facilities and easier regulatory compliance. Initiatives such as the Startup India Seed Fund Scheme, MAARG Mentorship Platform, National Startup Awards, BHASKAR and Startup India Investor Connect help entrepreneurs at different stages of their business journey, from ideation and prototype development to investment and market expansion.</p>
<blockquote>“Startup India, a flagship initiative of the Government of India, is intended to catalyse startup culture and build a strong and inclusive ecosystem for innovation and entrepreneurship in India.”</blockquote>
<p>Through these initiatives, DPIIT is building a vibrant, inclusive and innovation-driven startup ecosystem across India, encouraging participation from young entrepreneurs, innovators, women-led enterprises and businesses from emerging sectors and smaller cities.</p>
<p>By connecting startups with investors, industry leaders, institutions and government platforms, DPIIT is not only supporting individual business growth but also contributing to employment generation, technological advancement, economic development and India's vision of becoming a global hub for innovation and entrepreneurship.</p>
{im("p04_startup", "Startup Ecosystem Illustration", "startup-art")}''', "Bharat Mahotsav", "04", False, "DPIIT / LONDON / 2027"))

# Page 5: About Baroness (Dr) Sandip Verma
verma_roles_l = [
    "Former Energy and Climate Change Minister",
    "Former International Development Minister",
    "Former Prime Minister’s global champion to tackle violence against women and girls",
    "Former Government Chief Whip",
    "Former Opposition Minister for Cabinet, Health, Education and Equalities",
    "Former Chair, European External Affairs Committee",
    "Co-founder, Powerful Women; supporting the advancement of women in the energy sector",
    "Chair, Nexus Green Ltd, an international renewable EPC"
]
verma_roles_r = [
    "Former member, EU Select Committee",
    "Director, Domiciliary Care Services Ltd (UK adult care provider)",
    "Former Chair, UN Women UK, the national committee of UN Women, focused on women and girls",
    "Chancellor, Roehampton University",
    "Member, governing council, Southampton University",
    "Global adviser, Amity University",
    "President of APPG (All Party Parliamentary Group) India",
    "Founder, Global Influence Club (GIC)",
    "Founder, Women of Influence (WOI)"
]
P.append(page("host", "ABOUT", f'''<p class="kicker">Our Host</p>{h("About Baroness (Dr) Sandip Verma", "", "h2")}
<div class="host-card">{im("p05_verma", "Baroness (Dr) Sandip Verma", "host-img")}
<p class="host-meta">Member of the House of Lords<br>Former Minister of Energy &amp; Climate Change &amp; International Development (Govt of U.K.)<br>Chancellor of Roehampton University, London</p></div>
<h3 class="subh">Professional Profile</h3>
<p class="it">Baroness Verma is a highly influential global business leader who has held numerous political positions. Since entering the House of Lords in 2006, she has held several key Ministerial appointments in Government and opposition. Adept at leading teams from the front, she is strong in strategy development and transformational change, with significant experience chairing committees in the private and public sectors.</p>
<p class="it">A committed advocate of diversity and inclusion, she supports influential initiatives for a more inclusive working environment and society. She has led on gender and race discrimination through her political and committee roles, and served as the Prime Minister’s Ministerial global champion for tackling violence against women and girls.</p>
<p class="it">Baroness Verma has received numerous accolades as a business leader, politician and champion of rights and access to opportunities. Forthright and honest, she embraces cooperative support as the most successful way to achieve results.</p>
<h3 class="subh">Past &amp; present roles</h3>
<div class="g2"><div>{lis(verma_roles_l)}</div><div>{lis(verma_roles_r)}</div></div>''', "Bharat Mahotsav", "05", False, "SANDIP VERMA / LONDON / 2027"))

# Page 6: About Lucy Cavendish College, University of Cambridge
P.append(page("cambridge", "ABOUT", f'''{h("About", "Lucy Cavendish College, University of Cambridge", "h2")}
<div class="cam-logos">{im("p06_lucy", "Lucy Cavendish College, University of Cambridge", "cam-lucy")}{im("p06_cam_logo", "University of Cambridge", "cam-univ")}</div>
<p class="it">The University of Cambridge, located in Cambridge, England, is one of the world’s oldest and most prestigious institutions of higher learning. Founded in 1209 by scholars who migrated from Oxford following local disputes, it has spent more than eight centuries shaping global scholarship, science, and literature. Situated along the River Cam roughly 50 miles north of London, the university is deeply woven into the historic city itself, defined by Gothic chapels, medieval courtyards, and expansive green commons.</p>
<p class="it">Academically, Cambridge operates through a distinctive collegiate system comprising 31 self-governing colleges—such as Peterhouse (established in 1284), King’s, and Trinity—alongside specialized university departments and faculties. While departments deliver lectures, seminars, and laboratory practicals, the colleges provide accommodation, pastoral support, and Cambridge’s signature "supervisions"—intimate, small-group or one-on-one tutorials led by leading academics. This personalized approach fosters rigorous critical thinking and has propelled breakthroughs across mathematics, physics, medicine, and the humanities.</p>
<p class="it">Over the centuries, Cambridge has produced an extraordinary roster of alumni, including Sir Isaac Newton, Charles Darwin, Alan Turing, Stephen Hawking, and more than a hundred Nobel laureates. Beyond its research output and academic intensity, the university offers a vibrant student experience shaped by centuries-old traditions, punting on the river, competitive rowing, and hundreds of student-run societies. Today, it continues to attract students and researchers from around the globe, balancing its deep historical heritage with cutting-edge innovation.</p>
{im("p06_cam_strip", "University of Cambridge Campus", "full-bleed")}''', "Bharat Mahotsav", "06", False, "LCC CAMBRIDGE / LONDON / 2027"))

# Page 7: About IACCIA
P.append(page("iaccia", "ABOUT", f'''{h("About IACCIA", "", "h2")}
<div class="iaccia-top">{im("p07_iaccia", "India & Arab Countries Chamber of Commerce, Industry & Agriculture", "lg-iaccia")}{im("p07_babc", "Bharat-Arab Business Conclave 2026 IACCIA", "iaccia-babc")}</div>
<p>India &amp; Arab Countries Chamber of Commerce, Industry &amp; Agriculture (<b>IACCIA</b>) is an institutional organisation committed to strengthening and promoting economic, commercial, industrial and cultural relations between India and the Arab world. It serves as a significant bridge between Indian and Arab nations, bringing together businesses, entrepreneurs, investors, industry leaders, policymakers and government representatives on a common platform. Building upon the longstanding historical, cultural and economic relationships between the two regions, IACCIA endeavours to create new avenues for bilateral cooperation, trade expansion and mutual growth.</p>
<p>IACCIA works towards facilitating international trade, promoting investment opportunities and encouraging strategic collaborations between Indian and Arab businesses. Through its extensive network and institutional engagements, the Chamber provides a platform for business-to-business (B2B) interactions, trade delegations, international exhibitions, business summits, conferences and industry-specific networking initiatives. These engagements help organisations explore emerging markets, establish business partnerships and strengthen their international presence.</p>
<p>With a broad focus on diverse sectors, IACCIA seeks to promote cooperation across industries such as agriculture, tourism, hospitality, education, healthcare, infrastructure, manufacturing, technology, renewable energy, real estate and entrepreneurship. It aims to connect industry stakeholders with potential investors, facilitate the exchange of knowledge and expertise, and encourage innovation-driven partnerships. Special emphasis is also placed on supporting small and medium enterprises (SMEs), startups and emerging businesses in accessing international markets and expanding their commercial opportunities.</p>
<p>The Chamber also aims to strengthen institutional relationships by facilitating interactions between government bodies, trade associations, diplomatic missions, business councils and private-sector organisations. By organising high-level meetings, bilateral forums, business conferences and networking platforms, IACCIA contributes towards creating a conducive environment for policy dialogue, investment promotion and long-term economic partnerships. Such initiatives encourage greater participation from both Indian and Arab stakeholders in cross-border business and development activities.</p>
<p>Through its continued efforts, IACCIA envisions building a robust and sustainable India-Arab business ecosystem that promotes shared prosperity, economic development and international cooperation. Its objective is not only to facilitate trade and investment but also to nurture lasting relationships, encourage entrepreneurship, create new business opportunities and strengthen the economic ties between India and the Arab world. By bringing diverse stakeholders together, IACCIA aspires to become a catalyst for meaningful collaborations and mutually beneficial growth.</p>
<div class="iaccia-leaders">
<figure>{im("p07_waeil", "Dr. Waeil Awwad")}<figcaption><b>Dr. Waeil Awwad</b><span>Secretary General</span></figcaption></figure>
<figure>{im("p07_manish", "Shri Manish Sharma")}<figcaption><b>Shri Manish Sharma</b><span>Chair-Government Affairs</span></figcaption></figure>
</div>''', "Bharat Mahotsav", "07", False, "IACCIA / LONDON / 2027"))

# Page 8: 01. Bharat Connect & 02. Startup Showcase
P.append(page("bharat-connect", "ABOUT", f'''<div class="num">{h("<span class='o'>01.</span> Bharat Connect — Startup Showcase &amp; Business Summit")}</div>
<div class="g2 sp"><div><p class="lead2">Bharat Connect is a premier business and investment platform focused on strengthening economic collaboration between India and the global business community.</p><p>To be held in London, the summit creates opportunities across:</p><p>It brings together industry leaders, entrepreneurs, investors, policymakers and global business partners — connecting Indian enterprises with global investors and markets.</p><blockquote>Heritage Inspires Progress.<br>Culture Connects People.<br>Innovation Drives Tomorrow.</blockquote></div>
<div class="side" style="border:0;display:flex;align-items:center;justify-content:center">{im("bc", "Bharat Connect", "lg2")}</div></div>
{im("p08_strip1", "Bharat Connect Summit Highlights", "full-bleed")}
<hr class="hr" id="showcase">
<div class="num">{h("<span class='o'>02.</span> Startup Showcase — Featured Programme")}</div>
<p class="big">Where India's next big idea meets <span class="o">the world's stage.</span></p>
<p>A major highlight of the Bharat Connect’s Business Summit will be the Startup Showcase, aligned with the vision and objectives of the Government of India’s Startup India initiative, led by the Department for Promotion of Industry and Internal Trade.</p>
<p>Startup India, DPIIT seeks to transform India into a nation of job creators, building a strong and inclusive ecosystem that encourages innovation, drives sustainable economic growth, and enables Indian startups and technologies to scale globally.</p>
<p>Through the Startup Showcase, Bharat Connect 2027 will provide a platform for selected Indian startups to present their innovations, products, technologies, and business models to an international audience comprising investors, industry leaders, business partners, media, and potential customers from the UK and world wide.</p>
<p>The initiative will help create meaningful India–UK connections, opening pathways for investment, collaboration, market access, and global expansion.</p>
{im("p08_strip2", "Startup Showcase Panel & Networking", "full-bleed")}''', FT1, "08", False, "BHARAT CONNECT &amp; STARTUP / LONDON / 2027"))

# Page 9: 03. List of Categories for Startup + Day Structure + Participation Rationality
cats = [
    ("Agri Tech", "agriculture, animal husbandry, food processing"),
    ("FinTech", "includes InsurTech, financial literacy, digital lending"),
    ("HealthTech", "health &amp; wellness, MedTech, diagnostics"),
    ("EdTech", "education &amp; skill development"),
    ("Enterprise Tech &amp; SaaS", "B2B software, enterprise applications"),
    ("Deep Tech", "AI/ML, IoT, Robotics, Blockchain"),
    ("Industry 4.0 &amp; Manufacturing", "advanced/smart manufacturing"),
    ("Cleantech &amp; Renewable Energy", "energy, environment, sustainability"),
    ("Consumer, Retail &amp; E-commerce", ""),
    ("Textiles, Fashion &amp; Craft-Tech", ""),
    ("Travel, Transport &amp; Logistics", ""),
    ("Media &amp; Entertainment", ""),
    ("Space &amp; Defence Tech", ""),
    ("Drone Technology", "UAVs, aerial logistics, precision agriculture, surveillance &amp; mapping applications"),
    ("Security &amp; Enterprise Solutions", "")
]
cg = '<div class="cats">' + ''.join(f'<div><i>{i+1:02d}</i><p><b>{a}</b>{"<span>"+b+"</span>" if b else ""}</p></div>' for i, (a, b) in enumerate(cats)) + '</div>'
P.append(page("categories", "STARTUP SHOWCASE (CONTINUED)", f'''<div class="num">{h("<span class='o'>03.</span> List of Categories for Startup")}</div>{cg}
<div class="align-box"><h3 class="h sm">Bharat Connect Startup Showcase</h3><p class="it">(in alignment with Startup India, DPIIT vision)</p><i class="bar"></i><ul class="sq two"><li><b>Simplifying the path to global markets</b> — the Showcase gives startup founders a curated stage in front of investors and industry leaders, complementing Startup India DPIIT’s work to ease regulation, fast-track patents and simplify compliance for startups back at home.</li><li><b>Building capital and funding access</b> — by bringing mentors, incubators and investors into direct conversation with founders. The day echoes Startup India, DPIIT's own funding pathways, such as the Startup India, DPIIT Seed Fund Scheme (SISFS) and the Fund of Funds for Startups (FoF).</li><li><b>Opening market access</b> — the day opens international market and investor access for founders, mirroring Startup India, DPIIT's efforts to open public procurement (via GeM) and global trade routes to Indian startups.</li><li><b>Grassroots &amp; inclusive outreach</b> — in the spirit of Startup India, DPIIT's push to extend entrepreneurial infrastructure beyond metro cities into Tier 2, Tier 3 and rural India, the Showcase welcomes founders from across India's startup landscape onto one global stage.</li></ul></div>
<div class="nvb"><h3 class="h">Day Structure</h3><i class="bar"></i>{lis(["<b>Panel Discussion</b> — Key Imperatives for Building, Sustaining High-Growth Ventures and Market Expansion.", "<b>Showcase Sessions</b> — 50+ startups presenting alongside mentors, incubators and investors, with structured sessions for pitching, mentorship and deal-making.", "<b>Certificate Ceremony</b> — The day concludes with certificates presented to all participating startups and delegates, recognising their participation on this global platform."])}</div>
<p class="tagl">BUSINESS · STARTUPS · INNOVATIONS · FUTURE</p>
<div class="nvb nm"><h3 class="h">Participation Rationality for Startup Founders</h3><i class="bar"></i><ul class="sq two"><li><b>Strategic Matchmaking</b> — curated introductions to UK and European investors, buyers and business leaders relevant to your business.</li><li><b>Market Validation &amp; Localisation Feedback</b> — honest, real-world feedback on product-market fit outside India, plus insight into pricing, packaging and market norms abroad.</li><li><b>Media Visibility &amp; Brand Credibility</b> — professional photography and video of your pitch, and the chance to earn credibility-building testimonials for your website and pitch decks.</li><li><b>Cross-Border Benchmarking</b> — a clear read on where your startup stands globally, learning directly from international peers and judges.</li><li><b>A Funding Conversation</b> — a genuine opportunity to move from pitch to partnership, not just a demo slot.</li></ul></div>
{im("p09_strip", "Bharat Connect Startup Showcase Highlights", "strip")}''', FT1, "09", False, "BHARAT CONNECT &amp; STARTUP / LONDON / 2027"))

# Page 10: 04. Why Participate, 05 Take Away for Sponsors, 06 Take Away for Stakeholders & Associates
P.append(page("founders", "FOR FOUNDERS", f'''{im("p10_strip", "Networking & Gala Moments", "full-bleed top-bleed")}
<div class="num">{h("<span class='o'>04.</span> Why Participate — What You'll Take Home")}</div>
<p class="lead">Bharat Mahotsav London 2027 isn't just a stage — it's where India's next generation of founders step onto the world's radar.</p>
<ul class="sq two"><li><b>Global Visibility</b> — Put your brand in front of an international audience of investors, media and industry leaders, on a London stage.</li><li><b>Direct Investor Access</b> — Real, curated conversations with global investors - not a demo slot, a genuine shot at your next funding round.</li><li><b>Certification at Premium Educational Institute (Oxford/LSE)</b> — A full day of leadership and marketing panel discussions at a prestigious London University, capped with a certificate that belongs on your pitch deck.</li><li><b>Strategic Networking</b> — Share the platform with policymakers, industry leaders, mentors, incubators and fellow founders who've already built what you're building.</li><li><b>Cultural Positioning</b> — Align your brand with India's growth story, on a platform built around innovation, heritage and ambition.</li><li><b>B2B &amp; B2G Opportunities</b> — Build partnerships across public and private sectors that outlast the event itself.</li><li><b>Brand Association</b> — Be part of a defining India-on-the-world-stage moment, not just another expo booth.</li><li><b>Media &amp; Press Coverage</b> — Professional photography, video coverage and press mentions across Indian and international outlets - pitch-ready assets for your website and next raise.</li><li><b>Landmark Brand Association</b> — Be part of a defining India-on-the-world-stage moment, not just another expo booth.</li><li><b>Long-Term Relationships</b> — Long-term connections with investors, mentors and fellow founders that keep working for you long after Feb 2027.</li></ul>
<div class="num" style="margin-top:18px">{h("<span class='o'>05</span> Take Away for Sponsors")}</div>
<p class="lead">Put your brand at the centre of the conversation.</p>
<ul class="sq two"><li><b>Positioning of Brand</b> — Prime visibility across venues, print and digital assets.</li><li><b>Stage &amp; Session Branding</b> — Association with keynote and marquee sessions.</li><li><b>VIP Access</b> — Curated networking with dignitaries and business leaders.</li><li><b>Content &amp; Media Amplification</b> — Reach across press, digital and social platforms.</li><li><b>Delegate &amp; Investor Access</b> — Direct engagement with a targeted global audience.</li><li><b>Legacy Association</b> — Long-term brand recall tied to a landmark India platform.</li></ul>
<div class="num" style="margin-top:18px">{h("<span class='o'>06</span> Take Away for Stakeholders &amp; Associates")}</div>
<p class="lead">Stakeholders &amp; Associates carry more than an experience — with tangible outcomes that continue well beyond the event.</p>
<ul class="sq two"><li><b>New Business Leads</b> — Qualified connections across sectors &amp; geographies.</li><li><b>Investment Conversations</b> — Direct access to investors and decision-makers.</li><li><b>Cultural Exposure</b> — A platform to showcase heritage, craft &amp; creativity.</li><li><b>Media Visibility</b> — Coverage across international press and platforms.</li><li><b>Strategic Partnerships</b> — Collaborations that extend beyond London 2027.</li><li><b>Policy &amp; Trade Insight</b> — Perspective from government &amp; industry.</li><li><b>Global Network</b> — Relationships across business, startups and culture.</li><li><b>A Seat At The Table</b> — Recognition as part of India's growth story.</li></ul>''', FT1, "10", True, "BHARAT CONNECT &amp; STARTUP / LONDON / 2027"))

# Page 11: 07 Orientation for Startup at Lucy Cavendish College + Derek Jones
P.append(page("orientation", "FASHION · CULTURE · FELICITATION", f'''<div class="num">{h("<span class='o'>07</span> Orientation for Startup at Lucy Cavendish College")}</div>
<p class="lead">Leadership &amp; Entrepreneurship</p>
<p class="lead2">In an ever-evolving global landscape, the intersection of education and culture is more crucial than ever.</p>
<p>International Leadership Programme, which will be hosted at Lucy Cavendish College, Cambridge, on 21 February 2027. Programme delivery: We are pleased to confirm that Derek Jones, a Fellow of Lucy Cavendish College, will deliver a three-hour session as part of your Holistic Foundation Programme. Derek has very recently retired from his CEO role. His fee for preparing and delivering the session. You can find further information about Derek here: Derek Jones | Lucy Cavendish College.</p>
<p>Celebrating innovation and excellence in education, bringing together global educators and stakeholders to transformative achievements and advance teaching practices. With a focus on innovative recommendations, this event aims to unite educators, policymakers, and thought leaders in a dynamic dialogue, paving the way for a more inclusive and culturally rich educational framework.</p>
<div class="derek-row">{im("p11_derek", "Derek Jones", "derek-img")}<div class="derek-bio"><h4>Derek Jones</h4>
<p>Derek Jones was for over 16 years, the Chief Executive of Babraham Research Campus Ltd, which develops and manages the Babraham Research Campus. He brings over 30 years' experience in the life-science industry as a scientist and in business and corporate development, with first-hand experience of establishing biomedical ventures.</p>
<p>Derek began his career as a medicinal chemist at Merck before moving into business and corporate development at Chiroscience — one of the UK's first biotech companies, which grew from 17 staff to a FTSE 100 company. There he successfully negotiated and managed several multi-million-pound licensing agreements (including with Bristol-Myers Squibb, Purdue Pharma and Maruishi) and was part of the team that licensed the UK's first biotech product, Chirocaine.</p>
<p>In 2000, he co-founded BioWisdom, an IT/drug-discovery company. In 2002 he was appointed COO of DanioLabs, a therapeutics company using zebrafish as a model organism for drug discovery. He helped grow the company from 4 to 34 employees and raised around £10 million for VC-backed companies, before DanioLabs was sold to Vastox (now Summit plc) for £15 million in 2007.</p>
<p>He joined Babraham Bioscience Technologies Ltd (BBT) in 2008 as Chief Business Officer, with responsibility for the knowledge exchange and commercialisation (KEC) of the Babraham Institute's intellectual property portfolio, before becoming the Chief Executive of Babraham Research Campus Ltd.</p></div></div>
{im("p11_collage", "Cambridge & Oxford Leadership Sessions", "collage")}''', FT1, "11", False, "BHARAT CONNECT, STARTUP &amp; CAMBRIDGE / LONDON / 2027"))

# Page 12: 08 Swadeshi Parade & Airwalks
P.append(page("airwalks", "FASHION · CULTURE · FELICITATION", f'''<div class="row"><div class="num">{h("<span class='o'>08</span> Swadeshi Parade &amp; Airwalks")}</div>{im("p12_airwalks_logo", "Airwalks Logo", "aw-logo")}</div>
<p class="lead">Where Indian craftsmanship meets a global audience.</p>
<div class="g2"><p>Swadeshi Parade is a spectacular celebration of India's rich textile heritage, traditional attire and evolving fashion identity. It brings the beauty of Indian craftsmanship to the runway, showcasing the diversity of regional textiles, handlooms, indigenous techniques, traditional silhouettes and contemporary interpretations of Indian fashion. From the timeless elegance of Banarasi silk and Chikankari to the vibrant weaves and distinctive crafts of different regions, every ensemble tells a story of India's artistic legacy.</p><p>Airwalks brings together fashion, culture and India's heritage identity in an immersive international platform — spotlighting craftsmanship, design and contemporary expression.</p></div>
{lis(["<b>Fashion Shows</b> — Contemporary styles, designers and fashion icons.", "<b>Brand Showcase</b> — A platform for Indian and international brands.", "<b>Exhibitions &amp; Experiences</b> — Display of fashion, culture and craft."], "sq b3")}
{im("p12_collage", "Swadeshi Parade & Airwalks Runway Showcase", "collage")}''', FT1, "12", False, "SWADESHI PARADE &amp; AIRWALKS / LONDON / 2027"))

# Page 13: 09 Swadeshi Manch
P.append(page("swadeshi", "FASHION · CULTURE · FELICITATION", f'''<div class="num">{h("<span class='o'>09</span> Swadeshi Manch")}</div>
<p class="lead">Celebrating the Spirit of India. Showcasing the Soul of Swadeshi.</p>
<p>Swadeshi Manch is a vibrant cultural and creative platform dedicated to celebrating India's rich heritage, indigenous craftsmanship, traditional art forms and the spirit of self-reliance. It brings together the diverse cultural identities of India under one roof, creating a space where tradition meets contemporary expression. From regional crafts and handlooms to indigenous products, folk traditions and cultural experiences, Swadeshi Manch showcases the extraordinary diversity and creativity that define India.</p>
<p>The platform aims to empower local artisans, designers, weavers, entrepreneurs and homegrown brands by providing them with opportunities to connect, collaborate and reach wider audiences. It celebrates the stories behind India's handmade treasures, honours generations of craftsmanship and encourages appreciation for locally made products. By creating meaningful interactions between creators, communities and consumers, Swadeshi Manch aspires to strengthen the ecosystem of indigenous industries and promote the essence of Vocal for Local.</p>
{im("p13_collage", "Swadeshi Manch Cultural Showcase", "collage")}''', FT1, "13", False, "SWADESHI MANCH / LONDON / 2027"))

# Page 14: 10 Bharat Gaurav Sanman
P.append(page("samman", "FASHION · CULTURE · FELICITATION", f'''<div class="num">{h("<span class='o'>10</span> Bharat Gaurav Sanman")}</div>
<p>The Bharat Gaurav Sanman honours individuals of substance whose excellence and contribution have created a meaningful positive impact on society.</p>
<p>The platform recognises changemakers across society, culture, enterprise and public life, bringing their achievements before an influential global audience. The award celebrates the difference laureates have made — through their work, leadership, contribution and commitment.</p>
{im("p14_collage", "Bharat Gaurav Sanman Award Ceremonies", "collage")}''', FT1, "14", True, "BHARAT GAURAV SANMAN / LONDON / 2027"))

# Page 15: Luminaries of Bharat Mahotsav
lum15 = mk(15, [
    ("HH. Shriji Huzur Dr. Lakshyaraj Singh Ji Mewar of Udaipur", "77th Custodian of the illustrious 1,500-year-old House of Mewar"),
    ("Myles Stacey", "Former Advisor of UK Prime Ministers", "London, 2026"),
    ("Lord Loomba, CBE", "Member of the House of Lords of the United Kingdom", "London, 2026"),
    ("Shri Naorem Jogendrajit Singh (IFS)", "Director, Nehru Centre, Indian High Commission, London"),
    ("Manoj Tiwari", "Member of the Lok Sabha", "India, 2017 &amp; 2019"),
    ("Hon'ble Randhir Jaiswal", "Honorable Consul General of Indian Consulate", "New York, USA, 2023"),
    ("Sandhya Purecha", "The Chairperson Sangeet Natak Akademi, Govt. of India", "London, 2024"),
    ("Kalli Purie", "The Vice-Chairperson of the India Today Group", "London, 2019"),
    ("Smita Bhardwaj", "IAS, Chairperson of the Board of Secondary Education", "London, 2024"),
    ("Anuradha Goel", "The Chairperson PHDFWF", "London, 2018"),
    ("Dr. Vijay Mehta", "Founder &amp; Chairman : Mefcom Group", "London, 2019 &amp; 2026"),
    ("Amruta Fadnavis", "Banker, Actor, Singer &amp; Social Activist", "London, 2019 &amp; USA, 2023"),
    ("Dilip Chauhan", "Deputy Commissioner for Trade, Investment and Innovation", "USA, 2023"),
    ("Dr. Kanwarjeet Singh Kochhar", "Owner of Taurus Hotel", "Overseas, 2017 - 2026"),
    ("Vijay Goel", "Senior Partner, Singhania &amp; Co. (London)", "London 2025 &amp; 2026"),
    ("Ramesh Arora", "Holistic Hospitality", "London, 2026"),
    ("Amish Tripathi", "Former Director of The Nehru Centre, London", "London, 2023"),
    ("Raj Kumari Ratna Singh", "Ex. Member of Parliament, Lok Sabha", "London, 2023"),
    ("Shahnaz Hussain", "Founder of the Shahnaz Husain Group", "London, 2019"),
    ("Dr. Sathya Sindhuja", "Founder of Chakrasiddh", "London, 2026")
], start=2)
P.append(page("luminaries", "", f'''{h("Luminaries of", "Bharat Mahotsav", "h1")}
<p class="lead">Chief guests, Special Guest of Honour, Guest of Honour, and Bharat Gaurav Sanman Felicitation,</p>
<div class="g2 cards">{card("p15_00", "CHIEF GUEST", "Shri. Kanak Vardhan Singh Deo", "Deputy Chief Minister of State of Odisha, Minister of Agriculture, Government of India", "LONDON, 2026")}{card("p15_01", "CHIEF GUEST", "Meenakshi Lekhi", "Former Minister of State for External Affairs of India", "LONDON, SWITZERLAND, USA 2021-23")}</div>
{ppl(lum15, 5)}''', FT1, "15", False, LUM_HD))

# Page 16: Luminaries Continued (2)
lum16 = mk(16, [
    ("HH Maharani Sahiba Nivritti Kumari Mewar of Udaipur", "Founder of Vottary", "London, 2026"),
    ("Dr. Sadhna Shanker", "Finance &amp; author of science fiction", "London, 2025"),
    ("Tulika Pandey", "Scientist 'G' and Group Coordinator, Ministry of Electronics and Information Technology (MeitY), Government of India", "London, 2026"),
    ("Padma Shri – Shovana Narayan", "Indian Kathak Dancer", "London, 2024"),
    ("Dr. Dnyaneshwar Mulay", "IFS - Former Ambassador, Secretary to GOI and Advisor to National Skill Development Corporation", "Overseas, 2024 - 2026"),
    ("Mohd. Amin", "Ex Joint Director of Election Commission", "Overseas, 2020 - 2026"),
    ("Rima Sengupta", "Partner in the Banking and Finance Practice at Harold Benjamin Solicitors", "London, 2026"),
    ("Gauri Goel", "Chief Operating Officer", "London, 2025"),
    ("Samir Krishan Modi", "Managing Director, Modi Enterprise; Founder &amp; MD, Modicare Limited and Colorbar Cosmetics", "London, 2026"),
    ("Amit Dubey", "National Cyber Security Expert", "London, 2026"),
    ("Dr. Khushwinder Singh", "Chairperson, MGC", "London, 2025"),
    ("Mahendrasihn Jadeja", "Chairman of International Business and Trade Affairs at the South Asia Chamber of Commerce and Industry"),
    ("Vikas Khanna", "Indian-American celebrity chef and restaurateur", "USA, 2023"),
    ("Pruthvi Raj Reddy", "Entrepreneur", "London, 2022 - 2026"),
    ("Anu Malik", "Music Composer", "London, 2024"),
    ("Puran L. Jeswani", "Founder &amp; Chairman, Bhagwanti Group of Companies")
])
P.append(page("luminaries2", "", f'''<i class="bar"></i>{ppl(lum16, 4)}''', FT1, "16", True, LUM_HD))

# Page 17: Luminaries Continued (3)
lum17 = mk(17, [
    ("Manoj Garg", "Vice Chairman of Rail Land Development Authority", "London, 2026"),
    ("Mukul Gupta", "Chief Architect at Rail Land Development Authority", "London, 2026"),
    ("Vikram Shankar", "Entrepreneur And Creative Fund Engineer Major (MBA) in Finance, M.A. In Mass Communication Member Of ICSTI (Moscow)", "London, 2023"),
    ("Dr. Jyotsna Suri", "CMD, The Lalit Suri Hospitality Group", "London, 2024"),
    ("Kumud Dubey", "Senior ASIC verification Engineer at Boeing", "London, 2026"),
    ("Saurabh Gupta", "Head India Operations and special projects, VFS Global", "London, 2026"),
    ("Vijay Srivastava", "Vice Chancellor MSU Baroda University", "USA, 2022 - London, 2023"),
    ("Boney Kapoor", "Indian film producer", "London, 2019"),
    ("Dr. Satish Yadav", "Founder of Dronacharya", "London, 2026"),
    ("Chris Eubank", "British Former Professional Boxer", "London, 2023"),
    ("Dr. Vinod K. Verma", "Vice President, Group UP Corporate Affairs &amp; Head Regulatory Affairs, Aditya Birla Group", "London, 2018"),
    ("Sandeep Marwah", "President of AAFT", "London, 2018 &amp; 2025"),
    ("Jude Elie", "Presidential Candidate Haiti", "USA, 2022 &amp; London, 2023"),
    ("Dusty Lane", "Actor, Producer &amp; Director Hollywood", "USA, 2022 &amp; London, 2024"),
    ("TJ Myre", "Actor, Producer &amp; Director Hollywood", "USA, 2022 &amp; London, 2024"),
    ("Horst Otto Zangl", "Former Football Player", "London, 2025")
])
P.append(page("luminaries3", "", f'''<i class="bar"></i>{ppl(lum17, 4)}''', FT1, "17", True, LUM_HD))

# Page 18: Luminaries Continued (4)
lum18 = mk(18, [
    ("Manoj Gaur", "Chairman and Managing Director of the Gaurs Group", "London, 2023"),
    ("Richard Thompson", "Founder and Managing Director of RJT International", "London, 2026"),
    ("Utsav Mittal", "CEO of Xiarch Bharat", "London, 2026"),
    ("Prof (Dr.) Gaurav Grover", "Chairman, India Luxury Foundation", "London, 2024"),
    ("Unnati Singh", "Celebrity Makeup Artist", "USA, 2022 &amp; London, 2023"),
    ("Jyothish Booshan Satishkumar Parthasarathy", "Astrologer", "Overseas, 2018 - 2026"),
    ("Dhanashree Patil", "CEO of REDIO", "London, 2023 - 2026"),
    ("Manju Reddy", "Senior Clinical Psychology Consultant and counselor", "London, 2026"),
    ("Mr. Kunal Gupta", "Director, K.R. Mangalam Group of Schools and University", "London 2022"),
    ("Sangeeta Yadav", "Educationist", "London, 2026"),
    ("Sir Gary Sze Kong", "Philanthropist", "London 2025"),
    ("Rachana Chourasia Rajendran", "Secretary General of Taekwon-Do Association of India", "London 2022"),
    ("Mohan Singh Verma", "Ex. Councillor of Norway", "Norway 2022"),
    ("Ar. Gurpreet Singh Shah", "Principal, Creative Group", "London 2022"),
    ("Chetan Nagpal", "Architect at Ahluwalia Contracts.", "London, 2026"),
    ("Ashok Shrivastav", "Senior Editor, Doordarshan News", "London 2023")
])
P.append(page("luminaries4", "", f'''<i class="bar"></i>{ppl(lum18, 4)}''', FT1, "18", True, LUM_HD))

# Page 19: Swadeshi Manch, Swadeshi Parade & airwalks (1)
cul19 = mk(19, [
    ("Manndakini Bora", "Professional Playback Singer, Stage Artist", "London 2026"),
    ("Karishma Kapoor", "Actress", "London 2019"),
    ("Rina Dhaka", "International Celebrity Designer", "Overseas, 2018 - 2026"),
    ("Sandipp Soparrkar", "Choreographer &amp; Actor", "Overseas, 2018 - 2026"),
    ("Padma Shri Mahabir Singh Guddu", "Folk Singer", "Norway, 2022 &amp; London, 2023"),
    ("Josh Moreland", "Singer, USA", "USA, 2022 &amp; 2023"),
    ("Bali Brahmbhatt", "Performer &amp; Singer, London", "London, 2024 - 2025"),
    ("Vishal Shrivastav", "Singer", "Norway, 2022"),
    ("Sanjay Kapoor", "Indian Bollywood Actor", "London, 2019"),
    ("Avitesh Shrivastav", "Singer, India", "USA, 2023"),
    ("Francis Cardoso", "Dancer, Europe", "London, 2024 - 2026"),
    ("Simran Ahuja", "Anchor, India", "Overseas, 2018 - 2026"),
    ("Kiran Kore", "Lavni Dancer", "London, 2026"),
    ("Ragasudha Vinjamuri", "Founder of Sanskriti Centre for Cultural Excellence, London", "London, 2022 - 2023"),
    ("Swaraj Patil", "Drummer", "London, 2026"),
    ("Kamla Kaushik", "Singer &amp; Dancer, India", "Norway, 2022 &amp; London, 2026")
])
P.append(page("cultural", "", f'''{h("Swadeshi Manch, Swadeshi Parade &amp;", "airwalks", "h1")}{ppl(cul19, 4)}''', FT1, "19", False, LUM_HD))

# Page 20: Swadeshi Manch, Swadeshi Parade & airwalks (2)
cul20 = mk(20, [
    ("Tanisi Bhatt", "Founder of Surkh Amour", "London, 2026"),
    ("Angela Parkinson", "Fashion Designer &amp; Artist", "London, 2025"),
    ("Daiva Dawood", "Founder Crystal Daiva", "London, 2025"),
    ("Urmil Jeswani", "Founder Moru Japan", "London, 2026"),
    ("Jane Maria", "Opera Singer, London", "London, 2025"),
    ("Nina Naustdal", "Artist, London", "London, 2025 - 2026"),
    ("Gracy Singh", "Actress", "London, 2019"),
    ("Victoria Amerson", "Fashion Designer", "London, 2025"),
    ("Lucilia Couture", "Fashion Designer, London", "USA, 2023"),
    ("Sumeet Sachdev", "Founder of Sumeet's Step2Step Bollywood Dance Academy", "London, 2026"),
    ("Aleah Lake Wood", "Founder Integrity Magazine UK", "London, 2025"),
    ("Sunita Gupta", "Marqa - Lab Grown Diamonds", "London, 2026"),
    ("Purnima Shekar Venkatesh", "Founder at PDC Gurukul", "Switzerland, 2021"),
    ("Shalini Chauhan", "Fashion Designer", "London, 2019"),
    ("Mehraab", "Fashion Designer", "London, 2019"),
    ("Poonam Vohra", "Fashion Designer", "London, 2025")
])
P.append(page("cultural2", "", f'''{h("Swadeshi Manch, Swadeshi Parade &amp;", "airwalks", "h1")}{ppl(cul20, 4)}''', FT1, "20", False, LUM_HD))

# Page 21: Throw back — Cultural
P.append(page("throwback", "THROWBACK", f'''{h("Throw", "back", "h1")}<p class="lead">Cultural — USA, London, Dubai, Norway, Switzerland, Zurich, India</p>{im("p21_throwback", "Cultural Throwback", "tb-full")}''', FT1, "21", False, "BHARAT MAHOTSAV FESTIVALS - Throwback"))

# Page 22: Throw back — Business Summit & Felicitation
P.append(page("throwback-biz", "THROWBACK", f'''{h("Throw", "back", "h1")}<p class="lead">Business Summit &amp; Felicitation — USA, London, Dubai, Norway, Switzerland, Zurich, India</p>{im("p22_throwback", "Business Summit & Felicitation Throwback", "tb-full")}''', FT1, "22", False, "BHARAT MAHOTSAV FESTIVALS - Throwback"))

# Page 23: Legacy of Supporters & Associates + Media Print & Press
P.append(page("legacy", "BHARAT MAHOTSAV LONDON FEB - 2027", f'''{h("Legacy of Supporters &amp;", "Associates", "h1")}{im("p23_legacy", "Legacy of supporters and associates logos", "box18")}
<div class="media-h">{h("Media", "Print &amp; Press", "h1")}</div>
<div class="media23">{im("p23_press_logos", "Media and press logos")}{im("p23_press_print", "Media print coverage")}</div>''', FT1, "23", False, "BHARAT MAHOTSAV FESTIVALS - Supporters, Associates &amp; Media"))

# Page 24: Editions + Our Associates + Contact
caps = [
    ["Bharat Mahotsav Bharat Conclave -<b>London 2018</b>", "Bharat Mahotsav 15th Pravasi Bhartiya Divas,<b>Varanasi 2019</b>", "Bharat Mahotsav -<b>Dubai 2019</b>", "Bharat Mahotsav<b>Bharat Conclave &amp; Aavaran - London 2019</b>", "Bharat Mahotsav Santagiri To Khadigiri -<b>Delhi 2019</b>"],
    ["Bharat Mahotsav Hollywood Tribute -<b>USA 2020</b>", "Bharat Mahotsav -<b>Dubai 2021</b>", "Bharat Mahotsav -<b>Zurich 2021</b>", "Bharat Mahotsav Mehendi Utsav -<b>Delhi 2021</b>", "Bharat Mahotsav -<b>Varanasi 2021</b>"],
    ["Bharat Mahotsav -<b>London 2022</b>", "Bharat Mahotsav -<b>Norway 2022</b>", "Bharat Mahotsav -<b>USA 2022</b>", "Bharat Mahotsav -<b>London 2023</b>", "Bharat Mahotsav -<b>USA 2023</b>"],
    ["Bharat Mahotsav -<b>London 2024</b>", "Bharat Mahotsav -<b>London 2025</b>", "Bharat Mahotsav -<b>London 2026</b>"]
]
ed = ''.join(f'<div class="ed e{len(c)}">{im(f"p24_ed{k+1}", "Bharat Mahotsav editions", "strip")}<div class="cp">' + ''.join(f'<p>{x}</p>' for x in c) + '</div></div>' for k, c in enumerate(caps))
ext_icon = '<svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg>'
site_links = f'<div class="site-links"><a class="site-link" href="https://www.bharatconnect.live/" target="_blank" rel="noopener"><span>Official Summit Portal</span>{ext_icon}</a><span class="site-dot">·</span><a class="site-link" href="https://www.bharatmahotsavfestivals.com/" target="_blank" rel="noopener"><span>Bharat Mahotsav Festivals</span>{ext_icon}</a></div>'
P.append(page("editions", "", f'''<div class="ctr">{im("p24_bm_logo", "Bharat Mahotsav", "lg1")}<p class="lead big2">One India. One Vision. One Future.</p><i class="bar mid"></i></div>{ed}
<div id="contact"><div class="ctr"><h1 class="h assoc-h">Our <em>Associates</em></h1></div>{im("p24_assoc", "Our associates", "assoc24")}<div class="ctr"><p class="cd">Come. <span class="o">Discover Bharat.</span></p><i class="bar mid"></i><p class="c-link"><a href="mailto:cr@bharatmahotsav.net">cr@bharatmahotsav.net</a></p>{site_links}<p class="c-loc"><b>London, United Kingdom · Feb 2027</b></p></div></div>''', FT1, "24", False, "BHARAT MAHOTSAV FESTIVALS"))

css = open("style.css").read().replace("BRIDGE", u("p02_00")).replace("BCLOGO", u("bc"))
nav_dl = '<a class="download" href="bharat-connect-london-2027.pdf" download="Bharat-Connect-London-2027.pdf" target="_blank" rel="noopener"><svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" style="margin-right:5px;flex-shrink:0"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg>Download PDF</a>'
nav = f'<nav><div class="nav-inner"><div class="nw"><a href="#top">Cover</a><a href="#itinerary">Itinerary</a><a href="#about">About</a><a href="#dpiit">DPIIT</a><a href="#host">Our Host</a><a href="#cambridge">Cambridge</a><a href="#iaccia">IACCIA</a><a href="#bharat-connect">Summit</a><a href="#showcase">Showcase</a><a href="#founders">Founders</a><a href="#orientation">Orientation</a><a href="#airwalks">Airwalks</a><a href="#swadeshi">Swadeshi</a><a href="#samman">Sanman</a><a href="#luminaries">Luminaries</a><a href="#cultural">Cultural</a><a href="#throwback">Throwback</a><a href="#legacy">Legacy</a><a href="#editions">Editions</a><a href="#contact">Contact</a></div>{nav_dl}</div></nav>'
html = f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><title>Bharat Connect · London 19–22 February 2027</title><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@600;700;800&family=Playfair+Display:ital,wght@0,700;0,900;1,500;1,600&family=Source+Serif+4:ital,wght@0,400;0,600;0,700;1,400;1,600&display=swap"><style>{css}</style></head><body>{nav}{"".join(P)}</body></html>'
open(os.path.join(os.path.dirname(__file__), "index.html"), "w", encoding="utf-8").write(html)
open(os.path.join(os.path.dirname(__file__), "bharat-connect.html"), "w", encoding="utf-8").write(html)
print("HTML size:", round(len(html) / 1e6, 2), "MB")

chrome = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
pdf_out = os.path.join(os.path.dirname(__file__), "bharat-connect-london-2027.pdf")
idx_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "index.html")).replace("\\", "/")
if os.path.exists(chrome):
    subprocess.run([
        chrome, "--headless=new", "--disable-gpu",
        f"--print-to-pdf={pdf_out}", "--no-pdf-header-footer",
        f"file:///{idx_path}"
    ], timeout=45)
    if os.path.exists(pdf_out):
        print("Compiled PDF:", round(os.path.getsize(pdf_out) / 1e6, 2), "MB")
