(() => {
  const ofertas = {
    anual: ['Plano anual', 27.90],
    receitas: ['Plano anual + 100 receitas', 37.80],
    parcelado: ['Plano anual parcelado', 31.35]
  };
  const origem = new URLSearchParams(window.location.search);
  const fbclid = origem.get('fbclid');
  for (const botao of document.querySelectorAll('a[data-oferta]')) {
    const destino = new URL(botao.href);
    for (const chave of ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term']) {
      if (origem.has(chave)) destino.searchParams.set(chave, origem.get(chave).slice(0, 200));
    }
    if (fbclid) destino.searchParams.set('fbclid', fbclid);
    botao.href = destino.href;
    botao.addEventListener('click', () => {
      const [nome, valor] = ofertas[botao.dataset.oferta];
      window.fbq?.('trackCustom', 'ClickCheckout', { content_name: nome, value: valor, currency: 'BRL' });
    });
  }
})();
