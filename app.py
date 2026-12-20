import streamlit as st
import pandas as pd
from PIL import Image
from modules.analyzer import analyze_packaging
from modules.ai_review import ai_review

st.set_page_config(page_title='PACKWISE AI', page_icon='📦', layout='wide')
st.markdown('''<style>.block-container{padding-top:2rem;max-width:1200px}.hero{padding:1.5rem 1.8rem;border-radius:18px;background:linear-gradient(120deg,#102c2b,#1c5b50);color:white}.hero p{color:#d9eee8;margin-bottom:0}</style>''', unsafe_allow_html=True)
st.markdown('<div class="hero"><h1>📦 PACKWISE AI</h1><p>Packaging intelligence for less material waste, better space use and smarter product protection.</p></div>', unsafe_allow_html=True)
st.info('Prototype note: core calculations are transparent heuristics. An optional Gemini review can add a written assessment. This is not a regulatory or packaging-safety approval.')
with st.sidebar:
    st.header('Analysis settings')
    api_key = st.text_input('Gemini API key (optional)', type='password')
    st.caption('Core assessment works without an API key. Never commit API keys to GitHub.')
left, right = st.columns(2, gap='large')
with left:
    st.subheader('1. Product details')
    category = st.selectbox('Product category', ['Retail / general goods','Food (non-temperature-controlled)','Healthcare / medicine','Cosmetics','Fragile goods'])
    name = st.text_input('Product name','Glass skincare bottle')
    weight = st.number_input('Product weight (g)', min_value=1.0, value=250.0)
    pl = st.number_input('Product length (cm)', min_value=.1, value=8.0)
    pw = st.number_input('Product width (cm)', min_value=.1, value=8.0)
    ph = st.number_input('Product height (cm)', min_value=.1, value=15.0)
    protection = st.selectbox('Protection requirement',['Standard','Moderate','High / fragile'])
with right:
    st.subheader('2. Current packaging')
    material = st.selectbox('Primary material',['Corrugated cardboard','Paperboard','Plastic','Glass','Mixed materials','Flexible pouch','Other'])
    cl = st.number_input('Internal length (cm)', min_value=.1, value=15.0)
    cw = st.number_input('Internal width (cm)', min_value=.1, value=15.0)
    ch = st.number_input('Internal height (cm)', min_value=.1, value=20.0)
    pweight = st.number_input('Packaging weight (g)', min_value=0.0, value=80.0)
    notes = st.text_area('Other components / notes','Bubble wrap and paper filler')
    photo = st.file_uploader('Optional packaging photo', type=['png','jpg','jpeg'])
if photo:
    st.image(Image.open(photo), caption='Packaging reference', width=250)
if st.button('Analyse packaging', type='primary', use_container_width=True):
    data = {'product_name':name,'category':category,'product_weight_g':weight,'product_dims_cm':[pl,pw,ph],'protection':protection,'material':material,'package_dims_cm':[cl,cw,ch],'packaging_weight_g':pweight,'extra':notes}
    result = analyze_packaging(data)
    st.session_state['result'] = result
    st.session_state['input_data'] = data
    st.session_state['ai_review'] = None
    if api_key:
        with st.spinner('Generating optional AI review...'):
            st.session_state['ai_review'] = ai_review(data,result,api_key)
if 'result' in st.session_state:
    r=st.session_state['result']
    st.divider(); st.subheader('3. Packaging assessment')
    a,b,c,d=st.columns(4)
    a.metric('Approx. void space',f"{r['void_space_pct']:.1f}%")
    b.metric('Packaging / product weight',f"{r['packaging_to_product_ratio']:.1f}%")
    c.metric('Package volume',f"{r['package_volume_cm3']:,.0f} cm³")
    d.metric('Heuristic score',f"{r['efficiency_score']}/100")
    st.progress(r['efficiency_score']/100)
    st.markdown('### Findings')
    for x in r['findings']: st.write('• '+x)
    st.markdown('### Suggested actions')
    for x in r['recommendations']: st.write('• '+x)
    st.markdown('### Illustrative alternative'); st.write(r['alternative'])
    st.caption('Void space is a bounding-box estimate. It does not model product shape, cushioning, damage rates or certified packaging performance.')
    if st.session_state.get('ai_review'):
        st.markdown('### AI-generated review'); st.write(st.session_state['ai_review'])
    df=pd.DataFrame([{'Metric':'Approx. void space (%)','Value':round(r['void_space_pct'],1)},{'Metric':'Packaging/product weight (%)','Value':round(r['packaging_to_product_ratio'],1)},{'Metric':'Package volume (cm³)','Value':round(r['package_volume_cm3'],1)},{'Metric':'Heuristic score','Value':r['efficiency_score']}])
    st.download_button('Download assessment CSV',df.to_csv(index=False),'packwise_assessment.csv','text/csv')
