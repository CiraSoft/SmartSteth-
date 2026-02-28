import markdown
import asyncio
from playwright.async_api import async_playwright
import os
import re

def render_html():
    with open('projekat_stetoskop.md', 'r', encoding='utf-8') as f:
        md_text = f.read()

    # Rename to SmartSteth
    md_text = md_text.replace('vSteth', 'SmartSteth')
    md_text = md_text.replace('VSTETH', 'SMARTSTETH')

    html_content = markdown.markdown(md_text, extensions=['tables'])

    css = """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;600;700;800&family=Open+Sans:wght@300;400;600&display=swap');

        :root {
            --primary: #0F2027; /* Dark */
            --secondary: #203A43; 
            --accent: #2C5364; 
            --highlight: #00B4DB;
            --text-dark: #2C3E50;
            --text-light: #7F8C8D;
            --bg-light: #F8F9FA;
            --card-bg: #E8F4F8;
        }

        @page {
            size: A4;
            margin: 25mm 20mm;
        }

        @page :first {
            margin: 0mm;
        }

        body {
            font-family: 'Open Sans', sans-serif;
            color: var(--text-dark);
            line-height: 1.7;
            margin: 0;
            padding: 0;
            background-color: white;
            font-size: 11pt;
            box-sizing: border-box;
        }

        .cover-page {
            width: 100vw;
            height: 100vh;
            background: linear-gradient(135deg, var(--primary) 0%, var(--secondary) 50%, var(--accent) 100%);
            color: white;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            text-align: center;
            position: relative;
        }

        .cover-page::before {
            content: '';
            position: absolute;
            top: 0; left: 0; right: 0; bottom: 0;
            background: radial-gradient(circle at top right, rgba(0, 180, 219, 0.2), transparent 40%),
                        radial-gradient(circle at bottom left, rgba(0, 180, 219, 0.4), transparent 50%);
            z-index: 1;
        }

        .cover-content {
            z-index: 2;
        }

        .cover-page .subtitle {
            font-family: 'Montserrat', sans-serif;
            font-size: 16pt;
            font-weight: 300;
            letter-spacing: 4px;
            margin-bottom: 20px;
            text-transform: uppercase;
            color: #A0C4D8;
        }

        .cover-page h1 {
            font-family: 'Montserrat', sans-serif;
            font-size: 55pt;
            font-weight: 800;
            margin: 0;
            padding: 0;
            border: none;
            color: white;
            text-transform: uppercase;
            letter-spacing: 6px;
            text-shadow: 0px 4px 15px rgba(0,0,0,0.4);
        }

        .cover-page .author {
            margin-top: 30px;
            font-size: 12pt;
            font-weight: 300;
            color: #E0E0E0;
            max-width: 600px;
            line-height: 1.5;
            margin-left: auto;
            margin-right: auto;
        }
        
        /* Modern Header for content pages */
        h1, h2, h3 {
            font-family: 'Montserrat', sans-serif;
        }

        h2 {
            color: var(--primary);
            font-size: 18pt;
            margin-top: 35px;
            margin-bottom: 15px;
            padding-bottom: 5px;
            position: relative;
            page-break-after: avoid;
        }

        h2::after {
            content: '';
            position: absolute;
            left: 0;
            bottom: 0;
            height: 3px;
            width: 40px;
            background-color: var(--highlight);
        }

        h3 {
            color: var(--accent);
            font-size: 13pt;
            margin-top: 25px;
            margin-bottom: 12px;
            page-break-after: avoid;
        }

        p {
            margin-bottom: 12px;
            text-align: justify;
        }

        ul, ol {
            margin-bottom: 15px;
            padding-left: 20px;
        }

        li {
            margin-bottom: 6px;
        }

        strong {
            color: var(--primary);
            font-weight: 600;
        }

        /* Highlight Cards */
        .highlight-card {
            background-color: var(--card-bg);
            border-left: 5px solid var(--highlight);
            padding: 15px 20px;
            margin: 20px 0;
            border-radius: 0 8px 8px 0;
            box-shadow: 0 2px 10px rgba(0,0,0,0.03);
        }

        .highlight-card p {
            margin: 0;
            color: var(--secondary);
            text-align: left;
        }

        /* Beautiful Tables */
        table {
            width: 100%;
            border-collapse: collapse;
            margin: 25px 0;
            font-size: 10pt;
            page-break-inside: avoid;
            background-color: white;
            border-radius: 8px;
            overflow: hidden;
            box-shadow: 0 4px 15px rgba(0,0,0,0.06);
        }

        th, td {
            padding: 12px 15px;
            text-align: left;
            border-bottom: 1px solid #EAEAEA;
        }

        th {
            background-color: var(--primary);
            color: white;
            font-weight: 600;
            text-transform: uppercase;
            font-size: 8.5pt;
            letter-spacing: 1px;
        }

        tr:nth-child(even) {
            background-color: #FAFCFD;
        }

        tr:hover {
            background-color: #F0F7FA;
        }

        /* Helper classes */
        .page-break {
            page-break-before: always;
        }
        
        .footer-note {
            text-align: center;
            font-style: italic;
            color: var(--text-light);
            font-size: 9pt;
            margin-top: 30px;
            border-top: 1px solid #EEE;
            padding-top: 15px;
        }
        
        /* Prevent content wrapping right under the cover page */
        .content-wrapper {
            padding-top: 1px; /* trigger block formatting context */
        }
    </style>
    """

    # Remove the first H1 tag as it's replaced by the cover page
    html_content = re.sub(r'<h1>.*?</h1>', '', html_content, count=1)

    # Wrap Vision and Mission
    html_content = re.sub(
        r'(<p><strong>NAŠA VIZIJA</strong>.*?</p>)',
        r'<div class="highlight-card">\1</div>',
        html_content,
        flags=re.DOTALL
    )
    
    html_content = re.sub(
        r'(<p><strong>NAŠA MISIJA</strong>.*?</p>)',
        r'<div class="highlight-card">\1</div>',
        html_content,
        flags=re.DOTALL
    )

    full_html = f"""
    <!DOCTYPE html>
    <html lang="sr">
    <head>
        <meta charset="UTF-8">
        <title>Poslovni plan: SmartSteth</title>
        {css}
    </head>
    <body>
        <div class="cover-page">
            <div class="cover-content">
                <div class="subtitle">Poslovni plan i predlog projekta</div>
                <h1>SmartSteth</h1>
                <div class="author">Veštačka inteligencija u službi preventivne medicine i modernog e-Zdravstva.<br>Revolucija digitalne dijagnostike srca.</div>
            </div>
        </div>
        
        <div class="content-wrapper">
            {html_content}
            <div class="footer-note">SmartSteth &copy; 2026 - Poverljivo</div>
        </div>
    </body>
    </html>
    """

    with open('temp_smartsteth.html', 'w', encoding='utf-8') as f:
        f.write(full_html)

    return os.path.abspath('temp_smartsteth.html')

async def generate_pdf(html_path):
    async with async_playwright() as p:
        browser = await p.chromium.launch(args=["--disable-web-security"])
        page = await browser.new_page()
        # Wait until network is idle to fetch fonts
        await page.goto(f"file://{html_path}", wait_until="networkidle")
        await page.pdf(
            path="SmartSteth_Kompanijski_Izvestaj.pdf",
            format="A4",
            print_background=True,
            prefer_css_page_size=True
        )
        await browser.close()

def main():
    html_path = render_html()
    asyncio.run(generate_pdf(html_path))
    print("PDF successfully generated: SmartSteth_Kompanijski_Izvestaj.pdf")

if __name__ == '__main__':
    main()
