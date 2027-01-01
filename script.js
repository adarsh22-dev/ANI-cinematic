/**
 * Mr. BIRIYANIWALA by ANI — MASTER CINEMATIC SCROLL & GIF ENGINE
 * Drives 210-frame high-definition video scrub on scroll,
 * interactive dish hotspots, animated GIF showcase, multi-color themes,
 * horizontal craft timeline, kinetic typography, and audio atmosphere.
 */

document.addEventListener('DOMContentLoaded', () => {

  // =========================================================================
  // 01. AUDIO SYNTHESIS ENGINE (Warm chimes & culinary ember clicks)
  // =========================================================================
  let audioCtx = null;
  let soundEnabled = false;

  function initAudio() {
    if (!audioCtx) {
      audioCtx = new (window.AudioContext || window.webkitAudioContext)();
    }
    if (audioCtx.state === 'suspended') {
      audioCtx.resume();
    }
  }

  function playSoftChime(freq = 440, duration = 0.35) {
    if (!soundEnabled || !audioCtx) return;
    try {
      const osc = audioCtx.createOscillator();
      const gain = audioCtx.createGain();
      osc.type = 'sine';
      osc.frequency.setValueAtTime(freq, audioCtx.currentTime);
      gain.gain.setValueAtTime(0.08, audioCtx.currentTime);
      gain.gain.exponentialRampToValueAtTime(0.0001, audioCtx.currentTime + duration);
      osc.connect(gain);
      gain.connect(audioCtx.destination);
      osc.start();
      osc.stop(audioCtx.currentTime + duration);
    } catch (e) {}
  }

  function playEmberClick() {
    if (!soundEnabled || !audioCtx) return;
    try {
      const bufferSize = audioCtx.sampleRate * 0.04;
      const buffer = audioCtx.createBuffer(1, bufferSize, audioCtx.sampleRate);
      const data = buffer.getChannelData(0);
      for (let i = 0; i < bufferSize; i++) {
        data[i] = (Math.random() * 2 - 1) * Math.exp(-i / (bufferSize * 0.15));
      }
      const noise = audioCtx.createBufferSource();
      noise.buffer = buffer;
      const filter = audioCtx.createBiquadFilter();
      filter.type = 'bandpass';
      filter.frequency.value = 1400;
      const gain = audioCtx.createGain();
      gain.gain.value = 0.06;
      noise.connect(filter);
      filter.connect(gain);
      gain.connect(audioCtx.destination);
      noise.start();
    } catch (e) {}
  }

  const soundToggleBtn = document.getElementById('soundToggle');
  soundToggleBtn?.addEventListener('click', () => {
    initAudio();
    soundEnabled = !soundEnabled;
    soundToggleBtn.innerHTML = soundEnabled ? '<span>🔊</span>' : '<span>🔈</span>';
    soundToggleBtn.classList.toggle('active', soundEnabled);
    if (soundEnabled) playSoftChime(520, 0.4);
  });


  // =========================================================================
  // 02. MULTI-COLOR THEME ENGINE (User request: "some more diffrent color")
  // =========================================================================
  const themeBtns = document.querySelectorAll('.theme-btn');
  const quickColorBtn = document.getElementById('quickColorBtn');
  const themes = ['amber', 'emerald', 'ruby', 'amethyst', 'cobalt'];
  let currentThemeIdx = 0;

  function setTheme(name) {
    document.body.setAttribute('data-theme', name);
    localStorage.setItem('mrb_theme', name);
    currentThemeIdx = themes.indexOf(name);
    themeBtns.forEach(b => b.classList.toggle('active', b.dataset.palette === name));
    playSoftChime(390, 0.2);
  }

  const savedTheme = localStorage.getItem('mrb_theme');
  if (savedTheme && themes.includes(savedTheme)) {
    setTheme(savedTheme);
  }

  themeBtns.forEach(btn => {
    btn.addEventListener('click', () => setTheme(btn.dataset.palette));
  });

  quickColorBtn?.addEventListener('click', () => {
    currentThemeIdx = (currentThemeIdx + 1) % themes.length;
    setTheme(themes[currentThemeIdx]);
  });


  // =========================================================================
  // 03. 8 HERO DISH METADATA & HERITAGE VISUALS
  // =========================================================================
  const dishesData = [
    {
      num: '01',
      title: 'Chicken Dum Biryani',
      category: 'SIGNATURE · DUM',
      desc: 'Bone-in chicken and saffron basmati, sealed under dough and slow-cooked for ninety minutes. Served with salan and raita.',
      price: '$21.90',
      spices: ['Royal Saffron', 'Green Cardamom', 'Star Anise', 'Fried Birista', 'Mace Flower'],
      img: 'assets/clean_splashes/dish_01_open.jpg',
      frameStart: 0,
      frameTarget: 20,
      frameEnd: 29
    },
    {
      num: '02',
      title: 'Butter Chicken (Makhani)',
      category: 'MOST ORDERED',
      desc: 'Tandoor-charred chicken folded into a velvet tomato-makhani gravy, finished with white butter and toasted cashews.',
      price: '$22.90',
      spices: ['San Marzano Tomato', 'Kashmiri Mirch', 'Cashew Paste', 'Kasuri Methi', 'Cultured Butter'],
      img: 'assets/clean_splashes/dish_02_makhani.jpg',
      frameStart: 30,
      frameTarget: 45,
      frameEnd: 59
    },
    {
      num: '03',
      title: 'Tandoori Chicken',
      category: 'FROM THE TANDOOR',
      desc: 'Twelve-hour marinade, Kashmiri chilli, charcoal fire. Charred at the edges, juicy to the bone, served with charred onions.',
      price: '$16.90',
      spices: ['Kashmiri Red Chilli', 'Mustard Oil', 'Hung Curd', 'Ginger Garlic', 'Lemon & Onion Rings'],
      img: 'assets/clean_splashes/dish_03_tandoori.jpg',
      frameStart: 60,
      frameTarget: 75,
      frameEnd: 89
    },
    {
      num: '04',
      title: 'Lamb Seekh Kebab',
      category: 'CHARCOAL GRILL',
      desc: 'Hand-minced lamb pressed onto iron skewers, kissed with ghee the moment it leaves the fire, bursting with mint chutney.',
      price: '$18.90',
      spices: ['Minced Young Lamb', 'Fresh Mint Chutney', 'Roasted Cumin', 'Green Coriander', 'Raw Papaya'],
      img: 'assets/clean_splashes/dish_04_seekh.jpg',
      frameStart: 90,
      frameTarget: 105,
      frameEnd: 119
    },
    {
      num: '05',
      title: 'Paneer Tikka',
      category: 'VEGETARIAN',
      desc: 'Fresh paneer, capsicum and onion in an ajwain marinade. Smoky outside, soft inside, charred over white coals.',
      price: '$17.90',
      spices: ['Artisan Malai Paneer', 'Bell Pepper', 'Ajwain Seeds', 'Garam Masala', 'Chaat Amchoor'],
      img: 'assets/clean_splashes/dish_05_tikka.jpg',
      frameStart: 120,
      frameTarget: 135,
      frameEnd: 149
    },
    {
      num: '06',
      title: 'Dal Makhani',
      category: '24-HR SLOW SIMMER',
      desc: 'Whole black lentils simmered overnight over slow coals, finished with sweet dairy cream, white butter and ginger matchsticks.',
      price: '$17.90',
      spices: ['Black Urad Dal', 'Slow Charcoal Embers', 'Cultured Cream', 'Ginger Juliennes', 'A2 Desi Cow Ghee'],
      img: 'assets/clean_splashes/dish_06_dal.jpg',
      frameStart: 150,
      frameTarget: 165,
      frameEnd: 179
    },
    {
      num: '07',
      title: 'Garlic Butter Naan',
      category: 'CLAY OVEN TANDOOR',
      desc: 'Blistered against the incandescent 480°C tandoor wall, brushed with molten ghee, minced garlic and fresh garden coriander.',
      price: '$5.50',
      spices: ['Fermented Leavened Flour', 'Minced Fresh Garlic', 'Fresh Cilantro', 'Glistening Ghee', 'Kalonji'],
      img: 'assets/clean_splashes/dish_07_naan.jpg',
      frameStart: 180,
      frameTarget: 195,
      frameEnd: 209
    },
    {
      num: '08',
      title: 'Mango Lassi',
      category: 'TO COOL DOWN',
      desc: 'Alphonso mango churned with thick curd, cardamom and pistachio. The only way to end a royal feast.',
      price: '$7.50',
      spices: ['Ratnagiri Alphonso', 'Organic Thick Curd', 'Green Cardamom', 'Pistachio Slivers', 'Saffron'],
      img: 'assets/clean_splashes/dish_08_lassi.jpg',
      frameStart: 210,
      frameTarget: 225,
      frameEnd: 239
    }
  ];


  // =========================================================================
  // 04. 240-FRAME VIDEO SCRUB CANVAS ENGINE (Apple-Style Scroll Physics)
  // =========================================================================
  const TOTAL_FRAMES = 240;
  const loadedFrames = [];
  let loadedCount = 0;
  let isCanvasReady = false;

  const heroTrack = document.getElementById('heroTrack');
  const heroStickyStage = document.getElementById('heroStickyStage');
  const canvas = document.getElementById('heroScrubCanvas');
  const ctx = canvas ? canvas.getContext('2d') : null;

  const preloader = document.getElementById('preloader');
  const loaderCount = document.getElementById('loaderCount');
  const loaderBar = document.getElementById('loaderBar');

  const microIndex = document.getElementById('microIndex');
  const microCategory = document.getElementById('microCategory');
  const tableHotspots = document.querySelectorAll('.table-hotspot-item');
  const openDishBtnLabel = document.getElementById('openDishBtnLabel');
  const heroCopy = document.getElementById('heroCopy');
  const heroCopyTitle = document.getElementById('heroCopyTitle');
  const heroCopyDescription = document.getElementById('heroCopyDescription');

  let currentFrame = 0;
  let targetFrame = 0;
  let activeDishIdx = 0;

  // Preload all 240 native Full HD WebP frames
  function preloadHeroFrames() {
    for (let i = 0; i < TOTAL_FRAMES; i++) {
      const img = new Image();
      const idxStr = String(i).padStart(3, '0');
      img.src = `frames_native/frame_${idxStr}.webp`;
      img.onload = () => {
        loadedCount++;
        const pct = Math.min(100, Math.floor((loadedCount / TOTAL_FRAMES) * 100));
        if (loaderCount) loaderCount.textContent = String(pct).padStart(3, '0');
        if (loaderBar) loaderBar.style.width = `${pct}%`;

        // Once initial batch is ready or all ready, launch canvas
        if (loadedCount >= 30 && !isCanvasReady) {
          isCanvasReady = true;
          resizeCanvas();
          renderFrame(0);
        }

        if (loadedCount >= TOTAL_FRAMES) {
          setTimeout(() => {
            preloader?.classList.add('fade-out');
            document.body.classList.add('loaded');
          }, 250);
        }
      };
      img.onerror = () => {
        loadedCount++;
      };
      loadedFrames[i] = img;
    }
  }

  function resizeCanvas() {
    if (!canvas || !heroStickyStage) return;
    const dpr = window.devicePixelRatio || 1;
    const w = heroStickyStage.clientWidth;
    const h = heroStickyStage.clientHeight;

    canvas.width = w * dpr;
    canvas.height = h * dpr;
    renderFrame(Math.round(currentFrame));
  }

  window.addEventListener('resize', resizeCanvas);

  function renderFrame(frameIdx) {
    if (!ctx || !canvas) return;
    const img = loadedFrames[frameIdx];
    if (!img || !img.complete || img.naturalWidth === 0) return;

    const cw = canvas.width;
    const ch = canvas.height;

    // Fill background with deep black #080706
    ctx.fillStyle = '#080706';
    ctx.fillRect(0, 0, cw, ch);

    // Full Screen Edge-to-Edge Cover Scaling (Zero Pillarbox or Letterbox Gaps)
    const imgW = img.naturalWidth;
    const imgH = img.naturalHeight;
    const scale = Math.max(cw / imgW, ch / imgH);
    const dw = imgW * scale;
    const dh = imgH * scale;
    const dx = (cw - dw) / 2;
    const dy = (ch - dh) / 2;

    ctx.drawImage(img, dx, dy, dw, dh);
  }

  // Smooth lerp render loop
  function loopCanvasScrub() {
    const diff = targetFrame - currentFrame;
    if (Math.abs(diff) > 0.05) {
      currentFrame += diff * 0.22;
      renderFrame(Math.round(currentFrame));
      updateActiveDishUI(Math.round(currentFrame));
    }
    requestAnimationFrame(loopCanvasScrub);
  }
  requestAnimationFrame(loopCanvasScrub);

  // Determine active dish from frame index
  function updateActiveDishUI(frameIdx) {
    let matchedIdx = 0;
    for (let i = 0; i < dishesData.length; i++) {
      if (frameIdx >= dishesData[i].frameStart && frameIdx <= dishesData[i].frameEnd) {
        matchedIdx = i;
        break;
      }
    }

    if (matchedIdx !== activeDishIdx) {
      activeDishIdx = matchedIdx;
      playEmberClick();
      const d = dishesData[activeDishIdx];
      if (microIndex) microIndex.textContent = d.num;
      if (microCategory) microCategory.textContent = d.category;
      if (openDishBtnLabel) openDishBtnLabel.textContent = `${d.title.toUpperCase()} · RECIPE & HERITAGE`;
      if (heroCopyTitle) {
        const titleParts = d.title.split(' ');
        const emphasis = titleParts.pop();
        heroCopyTitle.innerHTML = `${titleParts.join(' ')} <em>${emphasis}</em>`;
      }
      if (heroCopyDescription) heroCopyDescription.textContent = d.desc;
      if (heroCopy) {
        heroCopy.classList.remove('copy-changing');
        void heroCopy.offsetWidth;
        heroCopy.classList.add('copy-changing');
      }

      tableHotspots.forEach((btn, idx) => {
        btn.classList.toggle('active', idx === activeDishIdx);
      });
    }
  }

  // Hotspot click: Smooth scroll to selected dish frame
  tableHotspots.forEach((btn, idx) => {
    btn.addEventListener('click', () => {
      if (!heroTrack) return;
      const targetF = dishesData[idx].frameTarget;
      const scrollRatio = targetF / (TOTAL_FRAMES - 1);
      const totalDist = heroTrack.offsetHeight - window.innerHeight;
      const targetScroll = heroTrack.offsetTop + scrollRatio * totalDist + 5;
      window.scrollTo({ top: targetScroll, behavior: 'smooth' });
      playSoftChime(480 + idx * 30, 0.25);
    });
  });


  // =========================================================================
  // 05. DISH DETAIL & CULINARY HERITAGE MODAL SYSTEM
  // =========================================================================
  const dishDetailModal = document.getElementById('dishDetailModal');
  const closeDishModalBtn = document.getElementById('closeDishModalBtn');
  const dishModalBackdrop = document.getElementById('dishModalBackdrop');
  const openDishModalBtn = document.getElementById('openDishModalBtn');
  const dishCenterTarget = document.getElementById('dishCenterTarget');

  const dishModalImg = document.getElementById('dishModalImg');
  const dishModalNum = document.getElementById('dishModalNum');
  const dishModalCategory = document.getElementById('dishModalCategory');
  const dishModalTitle = document.getElementById('dishModalTitle');
  const dishModalDesc = document.getElementById('dishModalDesc');
  const dishModalSpices = document.getElementById('dishModalSpices');
  const dishModalPrice = document.getElementById('dishModalPrice');

  function openDishDetail(idx) {
    const d = dishesData[idx];
    if (!d) return;

    if (dishModalImg) dishModalImg.src = d.img;
    if (dishModalNum) dishModalNum.textContent = `${d.num} / 08`;
    if (dishModalCategory) dishModalCategory.textContent = d.category;
    if (dishModalTitle) dishModalTitle.textContent = d.title;
    if (dishModalDesc) dishModalDesc.textContent = d.desc;
    if (dishModalPrice) dishModalPrice.textContent = d.price;

    if (dishModalSpices) {
      dishModalSpices.innerHTML = '';
      d.spices.forEach(sp => {
        const span = document.createElement('span');
        span.textContent = sp;
        dishModalSpices.appendChild(span);
      });
    }

    dishDetailModal?.classList.add('active');
    playSoftChime(560, 0.3);
  }

  function closeDishDetail() {
    dishDetailModal?.classList.remove('active');
  }

  openDishModalBtn?.addEventListener('click', () => openDishDetail(activeDishIdx));
  dishCenterTarget?.addEventListener('click', () => openDishDetail(activeDishIdx));
  closeDishModalBtn?.addEventListener('click', closeDishDetail);
  dishModalBackdrop?.addEventListener('click', closeDishDetail);


  // =========================================================================
  // 06. MASTER SCROLL HANDLER (Synchronizes Canvas Scrub + Rest of Website)
  // =========================================================================
  const stepsSection = document.getElementById('stepsSection');
  const stepsFilmstrip = document.getElementById('stepsFilmstrip');
  const stepsProgressFill = document.getElementById('stepsProgressFill');
  const mobileStepsQuery = window.matchMedia('(max-width: 768px)');
  const kineticBlock = document.getElementById('kineticBlock');
  const maskParallaxBg = document.getElementById('maskParallaxBg');
  const bannerDishImg = document.getElementById('bannerDishImg');

  function updateStepsProgress(progress) {
    if (stepsProgressFill) {
      stepsProgressFill.style.width = `${Math.max(0, Math.min(1, progress)) * 100}%`;
    }
  }

  stepsFilmstrip?.addEventListener('scroll', () => {
    if (mobileStepsQuery.matches) {
      const maxScroll = stepsFilmstrip.scrollWidth - stepsFilmstrip.clientWidth;
      updateStepsProgress(maxScroll > 0 ? stepsFilmstrip.scrollLeft / maxScroll : 0);
    }
  }, { passive: true });

  // Prepare Kinetic Typography Spans
  let kineticWordSpans = [];
  if (kineticBlock) {
    const raw = kineticBlock.innerHTML;
    const tempDiv = document.createElement('div');
    tempDiv.innerHTML = raw;

    function wrapTextNodes(node) {
      if (node.nodeType === 3) {
        const text = node.nodeValue;
        const words = text.split(/(\s+)/);
        const frag = document.createDocumentFragment();
        words.forEach(w => {
          if (w.trim().length > 0) {
            const span = document.createElement('span');
            span.className = 'k-word';
            if (['dum', 'chettinad', 'eleven', 'wedding', 'alone'].includes(w.toLowerCase().replace(/[^a-z]/g, ''))) {
              span.classList.add('gold-glow');
            }
            span.textContent = w;
            frag.appendChild(span);
            kineticWordSpans.push(span);
          } else {
            frag.appendChild(document.createTextNode(w));
          }
        });
        node.parentNode.replaceChild(frag, node);
      } else if (node.nodeType === 1 && !node.classList.contains('text-icon-badge')) {
        Array.from(node.childNodes).forEach(wrapTextNodes);
      }
    }
    Array.from(tempDiv.childNodes).forEach(wrapTextNodes);
    kineticBlock.innerHTML = tempDiv.innerHTML;
    kineticWordSpans = Array.from(kineticBlock.querySelectorAll('.k-word'));
  }

  let isTicking = false;

  function handleMasterScroll() {
    // --- A. HERO TRACK PINNED VIDEO SCRUB ---
    if (heroTrack) {
      const rect = heroTrack.getBoundingClientRect();
      const totalH = heroTrack.offsetHeight - window.innerHeight;
      const scrolled = -rect.top;
      const progress = Math.max(0, Math.min(1, scrolled / totalH));

      // Calculate target frame in [0, TOTAL_FRAMES - 1]
      targetFrame = Math.min(TOTAL_FRAMES - 1, Math.max(0, Math.floor(progress * (TOTAL_FRAMES - 1))));
    }

    // --- B. KINETIC TYPOGRAPHY SCROLL HIGHLIGHTING ---
    if (kineticBlock && kineticWordSpans.length > 0) {
      const kRect = kineticBlock.getBoundingClientRect();
      const vh = window.innerHeight;
      const kProg = Math.max(0, Math.min(1, (vh * 0.75 - kRect.top) / (vh * 0.6)));
      const wordsToLight = Math.floor(kProg * kineticWordSpans.length * 1.15);
      kineticWordSpans.forEach((span, i) => {
        span.classList.toggle('active', i <= wordsToLight);
      });
    }

    // --- C. HORIZONTAL 5 STEPS SCROLL TRACK ---
    if (stepsSection && stepsFilmstrip) {
      if (mobileStepsQuery.matches) {
        stepsFilmstrip.style.transform = '';
        const maxScroll = stepsFilmstrip.scrollWidth - stepsFilmstrip.clientWidth;
        updateStepsProgress(maxScroll > 0 ? stepsFilmstrip.scrollLeft / maxScroll : 0);
      } else {
        const sRect = stepsSection.getBoundingClientRect();
        const sTotal = stepsSection.offsetHeight - window.innerHeight;
        const sScrolled = -sRect.top;
        const sProgress = Math.max(0, Math.min(1, sScrolled / sTotal));

        const maxSlide = stepsFilmstrip.scrollWidth - window.innerWidth + (window.innerWidth * 0.12);
        stepsFilmstrip.style.transform = `translateX(-${sProgress * maxSlide}px)`;
        updateStepsProgress(sProgress);
      }
    }

    // --- D. GIANT MASK PARALLAX ---
    if (maskParallaxBg) {
      const gRect = maskParallaxBg.getBoundingClientRect();
      if (gRect.top < window.innerHeight && gRect.bottom > 0) {
        maskParallaxBg.style.transform = `translateY(${(window.innerHeight - gRect.top) * 0.15}px)`;
      }
    }

    // --- E. PARALLAX BANNER ---
    if (bannerDishImg) {
      const bRect = bannerDishImg.getBoundingClientRect();
      if (bRect.top < window.innerHeight && bRect.bottom > 0) {
        bannerDishImg.style.transform = `translateY(${(window.innerHeight - bRect.top) * 0.12}px)`;
      }
    }

    isTicking = false;
  }

  window.addEventListener('scroll', () => {
    if (!isTicking) {
      requestAnimationFrame(handleMasterScroll);
      isTicking = true;
    }
  }, { passive: true });


  // =========================================================================
  // 07. ELEVEN SPICES EXPLORER (Clicking rows updates active highlight)
  // =========================================================================
  const spiceRows = document.querySelectorAll('.spice-row');
  spiceRows.forEach(row => {
    row.addEventListener('click', () => {
      spiceRows.forEach(r => r.classList.remove('active'));
      row.classList.add('active');
      playSoftChime(460, 0.25);
    });
  });


  // =========================================================================
  // 08. "THE WHOLE TABLE" FLOATING CURSOR PLATE PREVIEW
  // =========================================================================
  const cursorFollower = document.getElementById('cursorFollower');
  const cursorFollowerImg = document.getElementById('cursorFollowerImg');
  const tableDishRows = document.querySelectorAll('.table-dish-row');

  let curMouseX = 0, curMouseY = 0;
  let followX = 0, followY = 0;

  window.addEventListener('mousemove', (e) => {
    curMouseX = e.clientX;
    curMouseY = e.clientY;
  });

  function lerpCursor() {
    followX += (curMouseX - followX) * 0.14;
    followY += (curMouseY - followY) * 0.14;
    if (cursorFollower) {
      cursorFollower.style.left = `${followX}px`;
      cursorFollower.style.top = `${followY}px`;
    }
    requestAnimationFrame(lerpCursor);
  }
  lerpCursor();

  tableDishRows.forEach(row => {
    row.addEventListener('mouseenter', () => {
      const src = row.dataset.img;
      if (cursorFollowerImg && src) {
        cursorFollowerImg.src = src;
      }
      cursorFollower?.classList.add('visible');
    });
    row.addEventListener('mouseleave', () => {
      cursorFollower?.classList.remove('visible');
    });
  });


  // =========================================================================
  // 09. TABLE RESERVATION FORM & BOOKING CONFIRMATION MODAL
  // =========================================================================
  const resForm = document.getElementById('resForm');
  const bookingModal = document.getElementById('bookingModal');
  const modalClose = document.getElementById('modalClose');
  const modalRefCode = document.getElementById('modalRefCode');
  const modalMsg = document.getElementById('modalMsg');

  resForm?.addEventListener('submit', (e) => {
    e.preventDefault();
    const name = document.getElementById('guestName')?.value || 'Guest';
    const guests = document.getElementById('resGuests')?.value || '4';
    const date = document.getElementById('resDate')?.value || 'Tonight';
    const time = document.getElementById('resTime')?.value || '7:30 PM';

    if (modalRefCode) {
      modalRefCode.textContent = `MRB-DUM-${Math.floor(1000 + Math.random() * 9000)}`;
    }
    if (modalMsg) {
      modalMsg.textContent = `Ceremonial table for ${guests} guests confirmed under ${name} on ${date} at ${time}.`;
    }

    bookingModal?.classList.add('active');
    playSoftChime(620, 0.5);
  });

  modalClose?.addEventListener('click', () => {
    bookingModal?.classList.remove('active');
    resForm?.reset();
  });


  // =========================================================================
  // 10. MOBILE MENU TOGGLE
  // =========================================================================
  const mobileToggle = document.getElementById('mobileToggle');
  const navLinks = document.getElementById('navLinks');
  mobileToggle?.addEventListener('click', () => {
    navLinks?.classList.toggle('open');
  });
  navLinks?.querySelectorAll('a').forEach(a => {
    a.addEventListener('click', () => navLinks?.classList.remove('open'));
  });

  // Start preloading frames immediately
  preloadHeroFrames();
  handleMasterScroll();
});