import plotly.graph_objects as go
import plotly.express as px
from wordcloud import WordCloud
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')
from utils.constants import COLORS, PLOTLY_TEMPLATE, PLOTLY_COLOR_SCALE, WORDCLOUD_COLORMAP, WORDCLOUD_WIDTH, WORDCLOUD_HEIGHT

def create_keyword_bar_chart(keywords: list[dict], title: str = 'Top Keywords') -> go.Figure:
    if not keywords:
        return go.Figure()
    # Sort for bar chart (ascending so highest is at top)
    keywords_sorted = sorted(keywords, key=lambda x: x['score'])
    kws = [k['keyword'] for k in keywords_sorted]
    scores = [k['score'] for k in keywords_sorted]
    
    fig = go.Figure(go.Bar(
        x=scores,
        y=kws,
        orientation='h',
        marker=dict(color=scores, colorscale=PLOTLY_COLOR_SCALE)
    ))
    fig.update_layout(
        title=title,
        template=PLOTLY_TEMPLATE,
        paper_bgcolor=COLORS['bg_dark'],
        plot_bgcolor=COLORS['bg_dark'],
        font_color=COLORS['text_primary'],
        margin=dict(l=20, r=20, t=40, b=20)
    )
    return fig

def create_frequency_chart(terms: list[tuple], title: str = 'Most Frequent Terms') -> go.Figure:
    if not terms:
        return go.Figure()
    kws = [t[0] for t in terms]
    counts = [t[1] for t in terms]
    
    fig = go.Figure(go.Bar(
        x=kws,
        y=counts,
        marker=dict(color=counts, colorscale=PLOTLY_COLOR_SCALE)
    ))
    fig.update_layout(
        title=title,
        template=PLOTLY_TEMPLATE,
        paper_bgcolor=COLORS['bg_dark'],
        plot_bgcolor=COLORS['bg_dark'],
        font_color=COLORS['text_primary'],
        margin=dict(l=20, r=20, t=40, b=20)
    )
    return fig

def create_word_cloud(word_freq: dict) -> plt.Figure:
    wc = WordCloud(
        width=WORDCLOUD_WIDTH,
        height=WORDCLOUD_HEIGHT,
        background_color=COLORS['bg_dark'],
        colormap=WORDCLOUD_COLORMAP
    )
    if word_freq:
        wc.generate_from_frequencies(word_freq)
    else:
        wc.generate("No Data Available")
        
    fig, ax = plt.subplots(figsize=(10, 5), facecolor=COLORS['bg_dark'])
    ax.imshow(wc, interpolation='bilinear')
    ax.axis('off')
    plt.tight_layout(pad=0)
    return fig

def create_sentence_length_chart(sentence_lengths: list[int]) -> go.Figure:
    if not sentence_lengths:
        return go.Figure()
    fig = px.histogram(
        x=sentence_lengths, 
        nbins=20,
        color_discrete_sequence=[COLORS['primary']]
    )
    fig.update_layout(
        title="Sentence Length Distribution",
        xaxis_title="Word Count",
        yaxis_title="Frequency",
        template=PLOTLY_TEMPLATE,
        paper_bgcolor=COLORS['bg_dark'],
        plot_bgcolor=COLORS['bg_dark'],
        font_color=COLORS['text_primary'],
        margin=dict(l=20, r=20, t=40, b=20)
    )
    return fig

def create_keyword_comparison_chart(keybert_keywords: list[dict], tfidf_keywords: list[dict]) -> go.Figure:
    fig = go.Figure()
    
    if keybert_keywords:
        kb_kws = [k['keyword'] for k in keybert_keywords[:10]]
        kb_scores = [k['score'] for k in keybert_keywords[:10]]
        fig.add_trace(go.Bar(name='KeyBERT', x=kb_kws, y=kb_scores, marker_color=COLORS['primary']))
        
    if tfidf_keywords:
        tf_kws = [k['keyword'] for k in tfidf_keywords[:10]]
        tf_scores = [k['score'] for k in tfidf_keywords[:10]]
        fig.add_trace(go.Bar(name='TF-IDF', x=tf_kws, y=tf_scores, marker_color=COLORS['accent']))

    fig.update_layout(
        title="Keyword Comparison (Top 10)",
        barmode='group',
        template=PLOTLY_TEMPLATE,
        paper_bgcolor=COLORS['bg_dark'],
        plot_bgcolor=COLORS['bg_dark'],
        font_color=COLORS['text_primary']
    )
    return fig

def create_summary_length_chart(summaries: dict) -> go.Figure:
    labels = []
    lengths = []
    for k, v in summaries.items():
        if v:
            labels.append(k.capitalize())
            lengths.append(len(v.split()))
            
    fig = go.Figure(go.Bar(
        x=labels,
        y=lengths,
        marker_color=[COLORS['primary'], COLORS['accent'], COLORS['accent_green']]
    ))
    fig.update_layout(
        title="Summary Word Counts",
        template=PLOTLY_TEMPLATE,
        paper_bgcolor=COLORS['bg_dark'],
        plot_bgcolor=COLORS['bg_dark'],
        font_color=COLORS['text_primary']
    )
    return fig
