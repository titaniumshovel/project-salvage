'use strict';

(() => {
  const scenes = [...document.querySelectorAll('#scenes li')].map(li => {
    const a = li.querySelector('a');
    return {
      a, time:Number(a.hash.slice(1)), pics:a.dataset.pics.split(' '),
      title:a.lastChild.textContent.trim(), text:li.querySelector('p').textContent
    };
  });
  const photos = JSON.parse(byId('photos').textContent);
  const sequence = [...new Set(scenes.flatMap(s => s.pics))];
  const pic = byId('picture'), holder = byId('player-box'), hint = byId('player-state');
  const glass = lens();
  const keyStore = 'salvage.public-2009.v1', film = 'oQ1LG955zWY';
  let playingFilm = false, player, ready = false, attempted = false, timeout;
  let shot = 'K08', scene, seconds = 32, pending = null, saved = new Set(), last = '';
  const valid = key => typeof key === 'string' && (sequence.includes(key) ||
      (/^t=\d{1,3}(?:\.\d{1,2})?$/.test(key) && Number(key.slice(2)) <= 185.7));
  const stamp = t => clock(Math.floor(Math.round(t * 100) / 100)) + '.' + pad(Math.round(t * 100) % 100);
  const reference = () => playingFilm ? 't=' + seconds.toFixed(2) : shot;
  const name = k => k.startsWith('t=') ? 'Film ' + stamp(Number(k.slice(2))) : 'Photo ' + k;
  const limit = t => Math.max(0, Math.min(185.65, t));
  const find = t => scenes.filter(s => t >= s.time).pop() || scenes[0];
  const link = key => new URL('#' + key, location.href).href;
  function announce(text) { byId('notice').textContent = text; }
  function setContext(s) {
    scene = s;
    byId('chooser').value = String(s.time);
    byId('question').textContent = s.title;
    byId('look').textContent = s.text;
    scenes.forEach(row => row.a.setAttribute('aria-current', String(s === row)));
  }
  function sync() {
    const k = reference();
    const flag = byId('flag');
    flag.setAttribute('aria-pressed', String(saved.has(k)));
    flag.textContent = saved.has(k) ? 'Flagged' : playingFilm ? 'Flag time' : 'Flag photo';
    const refText = playingFilm ? '≈ ' + stamp(seconds) : shot;
    if (byId('ref').textContent !== refText) byId('ref').textContent = refText;
    byId('report').href = '../?frame=' + encodeURIComponent(k) + '#contact';
    byId('play-text').textContent = playingFilm ? 'Film' : 'Film at ' + clock(seconds);
    for (const id of ['external','backup']) {
      byId(id).href = 'https://www.youtube.com/watch?v=' + (id === 'backup' ? 'svJXzH0tMAQ' : film) + '&t=' + Math.floor(seconds) + 's';
    }
  }
  function display() {
    byId('comparison').hidden = playingFilm;
    byId('movie').hidden = !playingFilm;
    byId('watch').setAttribute('aria-pressed', String(playingFilm));
    byId('still').setAttribute('aria-pressed', String(!playingFilm));
    if (!playingFilm) {
      const row = photos[shot];
      if (pic.getAttribute('src') !== '../dives/photos/' + shot + '.jpg') {
        pic.style.visibility='hidden';
        byId('missing').hidden = true;
        pic.src = '../dives/photos/' + shot + '.jpg';
        glass.reset();
      }
      pic.alt = row.alt;
      byId('caption').textContent = row.day + ' · © Heather Knowles';
      byId('full').href = pic.src;
      const near = scene.pics;
      byId('strip').replaceChildren(...near.map(key => {
        const b = document.createElement('button'), i = new Image(), l = document.createElement('span');
        i.src = '../dives/photos/' + key + '.jpg';
        i.alt = '';
        b.setAttribute('aria-current',String(key === shot));
        b.setAttribute('aria-label',key + '. ' + photos[key].alt);
        b.title = key + ' · ' + photos[key].day;
        l.textContent = key;
        b.append(i,l);
        b.onclick = () => {
          showPhoto(key, scene);
          byId('strip').querySelector('[aria-current=true]').focus({preventScroll:true});
        };
        return b;
      }));
    }
    announce('');
    sync();
  }
  function urlState(key) {
    if (location.hash !== '#' + key) history.replaceState(null,'','#' + key);
  }
  function showPhoto(key, context, time) {
    if (ready && playingFilm) player.pauseVideo();
    playingFilm = false;
    shot = key;
    setContext(context || scenes.find(s => s.pics.includes(shot)));
    seconds = time ?? scene.time;
    pending = null;
    display();
    urlState(time == null ? key : 't=' + time.toFixed(2));
  }
  function enabled(on) {
    for (const b of document.querySelectorAll('.transport button')) b.disabled = !on;
  }
  function playerFailed() {
    clearTimeout(timeout);
    ready = false;
    enabled(false);
    holder.hidden = true;
    hint.textContent = 'The embedded film couldn’t load. Try either public upload below, or choose Photo to inspect the stills. You can still flag this scene’s start time.';
  }
  function moveTo(t) {
    seconds = limit(t);
    pending = {t:seconds, since:performance.now()};
    const next = find(seconds);
    if (next !== scene) { setContext(next); shot = scene.pics[0]; }
    sync();
    urlState(reference());
    if (!ready) return;
    player.seekTo(seconds,true);
  }
  function tick() {
    if (!playingFilm || !ready) return;
    const t = player.getCurrentTime();
    if (!Number.isFinite(t) || t < 0) return;
    const state = player.getPlayerState();
    if (state === -1 || state === 5) return;
    if (pending && Math.abs(t-pending.t) > 0.75 && performance.now()-pending.since < 3500) return;
    pending = null;
    seconds = limit(t);
    if (find(seconds) !== scene) { setContext(find(seconds)); shot = scene.pics[0]; }
    if (reference() !== last) { sync(); last = reference(); }
  }
  function boot() {
    if (attempted) return;
    attempted = true;
    enabled(false);
    hint.textContent = 'Loading the Stellwagen Bank sanctuary film from YouTube…';
    timeout = setTimeout(playerFailed,14000);
    window.onYouTubeIframeAPIReady = () => {
      const initial = seconds;
      player = new window.YT.Player('player', {
        host:'https://www.youtube-nocookie.com',
        width:'100%', height:'100%', videoId:film,
        playerVars:{start:Math.floor(seconds),origin:location.origin,playsinline:1,rel:0,controls:1},
        events:{
          onReady:() => {
            clearTimeout(timeout);
            holder.hidden = false;
            player.getIframe().setAttribute('title','Stellwagen Bank National Marine Sanctuary · 2009 trawler film');
            ready = true; enabled(true);
            hint.textContent = 'Press play to watch from the selected time.';
            if (seconds !== initial || seconds % 1 !== 0) player.cueVideoById({videoId:film,startSeconds:seconds});
            setInterval(tick,200);
          },
          onStateChange:e => {
            if (!playingFilm && e.data === 1) player.pauseVideo();
            if (e.data === 1 || e.data === 2 || e.data === 0) hint.textContent = '';
            byId('pause').textContent = e.data === 1 ? 'Pause' : 'Play';
            tick();
          },
          onError:playerFailed
        }
      });
    };
    const script = document.createElement('script');
    script.src = 'https://www.youtube.com/iframe_api';
    script.onerror = playerFailed;
    document.head.append(script);
  }
  function watch(t) {
    playingFilm = true;
    setContext(find(t));
    seconds = limit(t);
    if (!scene.pics.includes(shot)) shot = scene.pics[0];
    display();
    if (!attempted) boot();
    moveTo(seconds);
  }
  function freeze() {
    if (playingFilm && ready) { player.pauseVideo(); tick(); }
    urlState(reference());
    return reference();
  }
  byId('watch').onclick = () => { if (!playingFilm) watch(seconds); };
  byId('still').onclick = () => {
    if (playingFilm) { tick(); showPhoto(shot,scene,seconds); }
  };
  byId('pause').onclick = () => {
    if (!ready) return;
    if (player.getPlayerState() === 1) player.pauseVideo();
    else {
      player.playVideo();
      setTimeout(() => {
        if (ready && playingFilm && [-1,5].includes(player.getPlayerState())) {
          hint.textContent = 'Press the play button inside the video to start at the selected time.';
        }
      },1400);
    }
  };
  for (const b of document.querySelectorAll('[data-step]')) {
    b.onclick = () => { freeze(); moveTo(seconds + Number(b.dataset.step)); };
  }
  for (const s of scenes) byId('chooser').add(new Option(clock(s.time) + ' · ' + s.title, String(s.time)));
  byId('chooser').onchange = e => scenes.find(s => s.time === Number(e.target.value)).a.click();
  for (const s of scenes) s.a.onclick = e => {
    if (e.ctrlKey || e.metaKey || e.altKey || e.shiftKey) return;
    e.preventDefault();
    if (playingFilm) watch(s.time);
    else showPhoto(s.pics[0],s);
    revealStage();
  };
  function restore() {
    const k = location.hash.slice(1);
    if (sequence.includes(k)) showPhoto(k);
    else if (valid(k) || /^\d{1,3}$/.test(k)) {
      const t = limit(Number(k.replace('t=','')));
      const s = find(t);
      showPhoto(s.pics[0], s, t);
      if (k.startsWith('t=')) announce('Choose Film to open the saved time at ' + stamp(t) + '.');
    } else showPhoto('K08');
  }
  function renderSaved() {
    byId('count').textContent = saved.size;
    byId('export').disabled = !saved.size;
    byId('flags').replaceChildren(...[...saved].map(k => chip(name(k), () => {
      if (k.startsWith('t=')) watch(Number(k.slice(2)));
      else showPhoto(k);
      revealStage();
    }, () => { saved.delete(k); renderSaved(); })));
    try {
      localStorage.setItem(keyStore,JSON.stringify([...saved]));
      byId('storage').textContent = saved.size ? 'Saved in this browser. Export a copy to keep the links. Nothing is sent when you flag a view.' : 'Flag a photo or a time to compare it later. Your flags stay in this browser.';
    } catch {}
    sync();
  }
  stepKeys(delta => {
    if (playingFilm) { if (ready) { freeze(); moveTo(seconds + delta); } }
    else {
      const n = scene.pics.indexOf(shot);
      showPhoto(scene.pics[(n + delta + scene.pics.length) % scene.pics.length],scene);
    }
  });
  byId('flag').onclick = () => {
    const key = freeze();
    if (saved.has(key)) saved.delete(key); else saved.add(key);
    renderSaved();
    announce(name(key) + (saved.has(key) ? ' saved.' : ' removed.'));
  };
  byId('report').addEventListener('click',freeze);
  byId('copy').onclick = async () => {
    const k = freeze(), url = link(k);
    try { await navigator.clipboard.writeText(url); announce('Link copied for ' + name(k) + '.'); }
    catch { announce('Copy this link: ' + url); }
  };
  byId('export').onclick = () => csvExport('project-salvage-flags.csv',
    [['view','public_reference'],...[...saved].map(k=>[name(k),link(k)])]);
  try { saved = new Set(JSON.parse(localStorage.getItem(keyStore) || '[]').filter(valid)); } catch {}
  restore();
  renderSaved();
  window.addEventListener('hashchange',restore);
  document.documentElement.classList.add('enhanced');
})();
