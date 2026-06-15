(function () {
  document.documentElement.classList.add('js');

  var selectors = [
    '.trust-band span',
    '.section-heading',
    '.feature-card',
    '.split-section > div',
    '.solution-item',
    '.testimonial-card',
    '.faq-list details',
    '.cta-section',
  ];
  var elements = document.querySelectorAll(selectors.join(','));

  if (!('IntersectionObserver' in window)) {
    elements.forEach(function (element) {
      element.classList.add('is-visible');
    });
    return;
  }

  elements.forEach(function (element, index) {
    element.classList.add('reveal');
    element.style.setProperty('--reveal-delay', Math.min(index % 4, 3) * 90 + 'ms');

    if (element.matches('.split-section > div:nth-child(1)')) {
      element.dataset.animate = 'fade-right';
    }

    if (element.matches('.split-section > div:nth-child(2), .cta-section')) {
      element.dataset.animate = 'fade-left';
    }

    if (element.matches('.feature-card, .testimonial-card')) {
      element.dataset.animate = 'zoom';
    }
  });

  var observer = new IntersectionObserver(function (entries) {
    entries.forEach(function (entry) {
      if (!entry.isIntersecting) {
        return;
      }

      entry.target.classList.add('is-visible');
      observer.unobserve(entry.target);
    });
  }, {
    rootMargin: '0px 0px -12% 0px',
    threshold: 0.16,
  });

  elements.forEach(function (element) {
    observer.observe(element);
  });
}());
