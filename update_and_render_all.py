import os, math, cv2, subprocess, time
import numpy as np
from PIL import Image, ImageDraw, ImageFont

WORKSPACE = r'c:\Users\ASUS\Downloads\New folder\ANI-cinematic-rebuild'
PRODUCT_VIDEOS_DIR = os.path.join(WORKSPACE, 'product_videos')
FONTS_DIR = os.path.join(WORKSPACE, r'assets\fonts')
FRAMES_DIR = os.path.join(WORKSPACE, r'frames_native')
os.makedirs(FRAMES_DIR, exist_ok=True)

# Typography Fonts - Bold, Majestic, High Contrast & Full Screen Scale
f_abril = ImageFont.truetype(os.path.join(FONTS_DIR, 'AbrilFatface-Regular.ttf'), 260)
f_playfair_bold = ImageFont.truetype(os.path.join(FONTS_DIR, 'PlayfairDisplay-Bold.ttf'), 66)
f_playfair_italic = ImageFont.truetype(os.path.join(FONTS_DIR, 'PlayfairDisplay-Italic.ttf'), 66)
f_num_italic = ImageFont.truetype(os.path.join(FONTS_DIR, 'PlayfairDisplay-Italic.ttf'), 115)
f_num_sub = ImageFont.truetype(os.path.join(FONTS_DIR, 'Outfit-Bold.ttf'), 26)
f_tag = ImageFont.truetype(os.path.join(FONTS_DIR, 'Outfit-Bold.ttf'), 16)
f_desc = ImageFont.truetype(os.path.join(FONTS_DIR, 'Outfit-Bold.ttf'), 19)
f_price = ImageFont.truetype(os.path.join(FONTS_DIR, 'PlayfairDisplay-Bold.ttf'), 38)
f_price_sub = ImageFont.truetype(os.path.join(FONTS_DIR, 'Outfit-Bold.ttf'), 16)
f_small = ImageFont.truetype(os.path.join(FONTS_DIR, 'Outfit-Bold.ttf'), 14)
f_menu_title = ImageFont.truetype(os.path.join(FONTS_DIR, 'Outfit-Bold.ttf'), 18)
f_menu_active = ImageFont.truetype(os.path.join(FONTS_DIR, 'Outfit-Bold.ttf'), 19)
f_menu_inactive = ImageFont.truetype(os.path.join(FONTS_DIR, 'Outfit-Bold.ttf'), 16)
f_stamp = ImageFont.truetype(os.path.join(FONTS_DIR, 'Outfit-Bold.ttf'), 10)

# 8 Authentic Dishes with Heroic Large Scale & Clean Video Maps
DISHES = [
    {
        'id': 0,
        'video_file': 'dish_01_biryani.mp4',
        'num': '01',
        'watermark': 'Biriyani',
        'tag': 'SIGNATURE  •  DUM',
        'title1': 'Chicken Dum',
        'title2': 'Biryani',
        'accent_color': (232, 154, 60), # Warm Amber Gold
        'desc': 'Bone-in chicken and saffron basmati, sealed\nunder dough and slow-cooked for ninety\nminutes. Served with salan and raita.',
        'price': '$21.90',
        'menu_name': '01  CHICKEN DUM BIRYANI',
        'scale': 0.90,
        'dy_offset': -25
    },
    {
        'id': 1,
        'video_file': 'dish_02_makhani.mp4',
        'num': '02',
        'watermark': 'Makhani',
        'tag': 'MOST ORDERED',
        'title1': 'Butter',
        'title2': 'Chicken',
        'accent_color': (240, 140, 50), # Makhani Orange
        'desc': 'Tandoor-charred chicken folded into a velvet\ntomato-makhani, finished with a cube of\nwhite butter and toasted cashews.',
        'price': '$22.90',
        'menu_name': '02  BUTTER CHICKEN',
        'scale': 0.90,
        'dy_offset': -25
    },
    {
        'id': 2,
        'video_file': 'dish_03_tandoori.mp4',
        'num': '03',
        'watermark': 'Tandoori',
        'tag': 'FROM THE TANDOOR',
        'title1': 'Tandoori',
        'title2': 'Chicken',
        'accent_color': (235, 85, 45), # Fiery Tandoori Red
        'desc': 'Twelve-hour marinade, Kashmiri chilli, and\ncharcoal fire. Charred at the edges, juicy\nto the bone, with charred onions.',
        'price': '$16.90',
        'menu_name': '03  TANDOORI CHICKEN',
        'scale': 0.91,
        'dy_offset': -25
    },
    {
        'id': 3,
        'video_file': 'dish_04_seekh.mp4',
        'num': '04',
        'watermark': 'Seekh',
        'tag': 'CHARCOAL GRILL',
        'title1': 'Lamb Seekh',
        'title2': 'Kebab',
        'accent_color': (220, 160, 55), # Spiced Cumin Gold
        'desc': 'Hand-minced lamb pressed onto iron skewers,\nkissed with ghee the moment it leaves the fire,\nbursting with mint chutney.',
        'price': '$18.90',
        'menu_name': '04  LAMB SEEKH KEBAB',
        'scale': 0.90,
        'dy_offset': -25
    },
    {
        'id': 4,
        'video_file': 'dish_05_tikka.mp4',
        'num': '05',
        'watermark': 'Tikka',
        'tag': 'VEGETARIAN',
        'title1': 'Paneer',
        'title2': 'Tikka',
        'accent_color': (232, 165, 55), # Golden Saffron
        'desc': 'Fresh paneer, capsicum and onion in an\najwain marinade. Smoky outside, soft inside,\ncharred over white coals.',
        'price': '$17.90',
        'menu_name': '05  PANEER TIKKA',
        'scale': 0.90,
        'dy_offset': -25
    },
    {
        'id': 5,
        'video_file': 'dish_06_dal.mp4',
        'num': '06',
        'watermark': 'Dal',
        'tag': '24-HR SLOW SIMMER',
        'title1': 'Dal',
        'title2': 'Makhani',
        'accent_color': (225, 175, 60), # Velvety Bukhara Cream
        'desc': 'Whole black lentils simmered overnight over slow\ncoals, finished with sweet dairy cream,\nwhite butter and ginger matchsticks.',
        'price': '$17.90',
        'menu_name': '06  DAL MAKHANI',
        'scale': 0.90,
        'dy_offset': -25
    },
    {
        'id': 6,
        'video_file': 'dish_07_naan.mp4',
        'num': '07',
        'watermark': 'Naan',
        'tag': 'CLAY OVEN TANDOOR',
        'title1': 'Garlic Butter',
        'title2': 'Naan',
        'accent_color': (235, 170, 60), # Honeyed Butter Gold
        'desc': 'Blistered against the incandescent 480°C tandoor\nwall, brushed with molten ghee, minced\ngarlic and fresh coriander.',
        'price': '$5.50',
        'menu_name': '07  GARLIC BUTTER NAAN',
        'scale': 0.83,
        'dy_offset': -25
    },
    {
        'id': 7,
        'video_file': 'dish_08_lassi.mp4',
        'num': '08',
        'watermark': 'Lassi',
        'tag': 'TO COOL DOWN',
        'title1': 'Mango',
        'title2': 'Lassi',
        'accent_color': (245, 185, 35), # Sun-Ripe Alphonso
        'desc': 'Alphonso mango churned with thick curd,\ncardamom and pistachio. The only way to end\na royal feast.',
        'price': '$7.50',
        'menu_name': '08  MANGO LASSI',
        'scale': 0.90,
        'dy_offset': -25
    }
]

TOTAL_FRAMES = 240
DISH_COUNT = len(DISHES)
FRAMES_PER_DISH = 30 # 240 / 8 = 30

needed_video_frames = {d: set() for d in range(DISH_COUNT)}

for f in range(TOTAL_FRAMES):
    d_idx = min(f // FRAMES_PER_DISH, DISH_COUNT - 1)
    local_f = f % FRAMES_PER_DISH
    is_trans = (d_idx < DISH_COUNT - 1 and local_f >= 24)
    trans_t = (local_f - 24) / 6.0 if is_trans else 0.0
    
    if not is_trans:
        if d_idx < DISH_COUNT - 1:
            v_idx = int((local_f / 23.0) * 191)
        else:
            v_idx = int((local_f / 29.0) * 191)
        needed_video_frames[d_idx].add(v_idx)
    else:
        # Current dish at peak motion during transition
        needed_video_frames[d_idx].add(191)
        # Next dish enters with early motion
        next_v_idx = int(trans_t * 20)
        needed_video_frames[d_idx + 1].add(next_v_idx)

print('Pre-extracting and inpainting video frames for all 8 dishes...')
t0 = time.time()

cached_dish_frames = {}
watermark_mask = np.zeros((1080, 1920), dtype=np.uint8)
watermark_mask[855:945, 1695:1785] = 255

for d_info in DISHES:
    d_id = d_info['id']
    v_path = os.path.join(PRODUCT_VIDEOS_DIR, d_info['video_file'])
    needed_set = needed_video_frames[d_id]
    
    cached_dish_frames[d_id] = {}
    cap = cv2.VideoCapture(v_path)
    cur_idx = 0
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        if cur_idx in needed_set:
            if frame.shape[:2] != (1080, 1920):
                frame = cv2.resize(frame, (1920, 1080), interpolation=cv2.INTER_LANCZOS4)
            clean_frame = cv2.inpaint(frame, watermark_mask, 7, cv2.INPAINT_TELEA)
            cached_dish_frames[d_id][cur_idx] = clean_frame
        cur_idx += 1
        
    cap.release()
    print(f"Dish {d_id+1} ({d_info['watermark']}): cached {len(cached_dish_frames[d_id])} video frames")

print(f"All 8 dishes cached in {time.time() - t0:.2f}s!")

# Pre-render rotating circular stamp generator
def create_stamp(angle_deg=0):
    size = 130
    stamp = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    sdraw = ImageDraw.Draw(stamp)
    cx, cy = size // 2, size // 2
    r_text = 48
    
    sdraw.ellipse([cx - 58, cy - 58, cx + 58, cy + 58], outline=(155, 128, 88, 120), width=1)
    text = "AUTHENTIC HYDERABAD RECIPE • MR. BIRIYANIWALA • "
    total_chars = len(text)
    angle_step = 360.0 / total_chars
    
    for i, ch in enumerate(text):
        theta_deg = angle_deg + i * angle_step
        theta_rad = math.radians(theta_deg)
        x = cx + r_text * math.cos(theta_rad)
        y = cy + r_text * math.sin(theta_rad)
        
        char_img = Image.new('RGBA', (20, 20), (0, 0, 0, 0))
        cdraw = ImageDraw.Draw(char_img)
        cdraw.text((5, 2), ch, font=f_stamp, fill=(215, 185, 135, 225))
        rot_char = char_img.rotate(-theta_deg - 90, resample=Image.BICUBIC)
        stamp.paste(rot_char, (int(x - 10), int(y - 10)), rot_char)
        
    sdraw.ellipse([cx - 15, cy - 15, cx + 15, cy + 15], fill=(28, 22, 16, 230), outline=(218, 165, 32, 160), width=1)
    sdraw.arc([cx - 8, cy - 7, cx + 8, cy - 2], 180, 360, fill=(232, 154, 60, 240), width=2)
    sdraw.chord([cx - 7, cy - 3, cx + 7, cy + 7], 0, 180, fill=(232, 154, 60, 220), outline=(232, 154, 60, 240))
    return stamp

def ease_in_out(t):
    return t * t * (3.0 - 2.0 * t)

def ease_out(t):
    return 1.0 - (1.0 - t)**2

def ease_in(t):
    return t * t

def render_exact_frame(frame_idx, total_frames=240):
    w, h = 1920, 1080
    dish_count = DISH_COUNT
    frames_per_dish = FRAMES_PER_DISH # 30
    
    dish_idx = min(frame_idx // frames_per_dish, dish_count - 1)
    local_f = frame_idx % frames_per_dish
    
    cur_dish = DISHES[dish_idx]
    has_next = (dish_idx < dish_count - 1)
    next_dish = DISHES[dish_idx + 1] if has_next else None
    
    trans_t = 0.0
    is_transition = False
    if has_next and local_f >= 24:
        is_transition = True
        trans_t = ease_in_out((local_f - 24) / 6.0)
        
    # 1. Base Dark Luxury Canvas
    canvas = np.zeros((h, w, 3), dtype=np.uint8)
    canvas[:, :] = (8, 7, 6) # Pure solid black #080706
    
    # Dynamic Radial Glow
    glow_color = cur_dish['accent_color']
    if is_transition and next_dish:
        gc1 = np.array(cur_dish['accent_color'], dtype=float)
        gc2 = np.array(next_dish['accent_color'], dtype=float)
        glow_color = tuple((gc1 * (1 - trans_t) + gc2 * trans_t).astype(int))
        
    center_x, center_y = w // 2, h // 2 - 30
    y_coords, x_coords = np.ogrid[:h, :w]
    dist = np.sqrt((x_coords - center_x)**2 + (y_coords - center_y)**2)
    max_r = 780.0
    glow = np.clip(1.0 - (dist / max_r), 0, 1)**2.0
    canvas[:, :, 0] = np.clip(canvas[:, :, 0] + glow * (glow_color[2] * 0.25), 0, 255).astype(np.uint8)
    canvas[:, :, 1] = np.clip(canvas[:, :, 1] + glow * (glow_color[1] * 0.45), 0, 255).astype(np.uint8)
    canvas[:, :, 2] = np.clip(canvas[:, :, 2] + glow * (glow_color[0] * 0.70), 0, 255).astype(np.uint8)
    
    # 2. Blend Video Frames with Heroic Scale
    float_dy = math.sin((local_f / 30.0) * math.pi * 2.0) * 4.0

    def blend_video_frame(v_frame, scale=0.90, dy_offset=0, alpha=1.0):
        if alpha <= 0.005 or v_frame is None:
            return
        scaled_w = int(w * scale)
        scaled_h = int(h * scale)
        resized_video = cv2.resize(v_frame, (scaled_w, scaled_h), interpolation=cv2.INTER_LANCZOS4)
        
        v_y, v_x = np.ogrid[:scaled_h, :scaled_w]
        f_l = np.clip(v_x / 80.0, 0, 1)
        f_r = np.clip((scaled_w - v_x) / 80.0, 0, 1)
        f_t = np.clip(v_y / 50.0, 0, 1)
        f_b = np.clip((scaled_h - v_y) / 80.0, 0, 1)
        edge_alpha = (f_l * f_r * f_t * f_b)[:, :, np.newaxis]
        
        gray = cv2.cvtColor(resized_video, cv2.COLOR_BGR2GRAY)
        luma = np.clip((gray.astype(float) - 6) / 22.0, 0, 1)[:, :, np.newaxis]
        total_mask = edge_alpha * luma * alpha
        
        target_x = (w - scaled_w) // 2
        target_y = (h - scaled_h) // 2 + int(dy_offset)
        
        src_y1 = max(0, -target_y)
        src_x1 = max(0, -target_x)
        src_y2 = min(scaled_h, h - target_y)
        src_x2 = min(scaled_w, w - target_x)
        
        c_y1 = max(0, target_y)
        c_x1 = max(0, target_x)
        c_y2 = min(h, target_y + scaled_h)
        c_x2 = min(w, target_x + scaled_w)
        
        if c_y2 > c_y1 and c_x2 > c_x1:
            sub_mask = total_mask[src_y1:src_y2, src_x1:src_x2]
            sub_img = resized_video[src_y1:src_y2, src_x1:src_x2].astype(float)
            canvas_roi = canvas[c_y1:c_y2, c_x1:c_x2].astype(float)
            blended = sub_img * sub_mask + canvas_roi * (1.0 - sub_mask)
            canvas[c_y1:c_y2, c_x1:c_x2] = np.clip(blended, 0, 255).astype(np.uint8)

    base_scale = cur_dish['scale']
    base_dy = cur_dish['dy_offset']

    if not is_transition:
        if dish_idx < dish_count - 1:
            cur_v_idx = int((local_f / 23.0) * 191)
        else:
            cur_v_idx = int((local_f / 29.0) * 191)
        cur_frame = cached_dish_frames[dish_idx].get(cur_v_idx)
        blend_video_frame(cur_frame, scale=base_scale, dy_offset=base_dy + float_dy, alpha=1.0)
    else:
        # Cross-fade between current dish (peak motion) and next dish (entry motion)
        cur_frame = cached_dish_frames[dish_idx].get(191)
        cur_dy = base_dy + float_dy - ease_in(trans_t) * 45.0
        cur_scale = base_scale - trans_t * 0.04
        blend_video_frame(cur_frame, scale=cur_scale, dy_offset=cur_dy, alpha=1.0 - trans_t)
        
        next_v_idx = int(trans_t * 20)
        next_frame = cached_dish_frames[dish_idx + 1].get(next_v_idx)
        next_base_scale = next_dish['scale']
        next_base_dy = next_dish['dy_offset']
        next_dy = next_base_dy + (1.0 - ease_out(trans_t)) * 55.0
        next_scale = next_base_scale - 0.04 + trans_t * 0.04
        blend_video_frame(next_frame, scale=next_scale, dy_offset=next_dy, alpha=trans_t)

    # 3. Watermark Layer (Abril Fatface, Creamy Soft Butter)
    pil_bg = Image.fromarray(cv2.cvtColor(canvas, cv2.COLOR_BGR2RGB)).convert('RGBA')
    wm_overlay = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    wm_draw = ImageDraw.Draw(wm_overlay)
    
    wm_y = 690
    wm_base_alpha = 215
    wm_color_rgb = (244, 236, 219) # Soft creamy butter
    
    if is_transition and next_dish:
        old_y = int(wm_y - trans_t * 45)
        old_a = int(wm_base_alpha * (1 - trans_t))
        bbox = f_abril.getbbox(cur_dish['watermark'])
        tw = bbox[2] - bbox[0]
        wm_draw.text(((w - tw) // 2, old_y), cur_dish['watermark'], font=f_abril, fill=(*wm_color_rgb, old_a))
        
        new_y = int(wm_y + (1 - trans_t) * 45)
        new_a = int(wm_base_alpha * trans_t)
        nbbox = f_abril.getbbox(next_dish['watermark'])
        ntw = nbbox[2] - nbbox[0]
        wm_draw.text(((w - ntw) // 2, new_y), next_dish['watermark'], font=f_abril, fill=(*wm_color_rgb, new_a))
    else:
        bbox = f_abril.getbbox(cur_dish['watermark'])
        tw = bbox[2] - bbox[0]
        wm_draw.text(((w - tw) // 2, wm_y), cur_dish['watermark'], font=f_abril, fill=(*wm_color_rgb, wm_base_alpha))
        
    pil_bg = Image.alpha_composite(pil_bg, wm_overlay)
    
    # 4. Vector UI Elements with Reference Layout & Bold High Contrast
    ui_overlay = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(ui_overlay)
    
    # 4A. Rotating Circular Stamp removed per user request
    
    # 4B. Left Column UI (Crisp, Bold, High Contrast, ZERO Overlap on Transitions)
    lx = 95
    num_y = 255
    
    draw.text((lx, 230), "•  ANJAPPAR · CHETTINAD", font=f_tag, fill=(235, 195, 135, 255))
    
    if is_transition and next_dish:
        # Clean switch at 50% transition
        if trans_t < 0.5:
            sub_t = trans_t / 0.5
            fade = 1.0 - sub_t
            dy = -int(sub_t * 22)
            alpha_val = int(255 * fade)
            
            draw.text((lx, num_y + dy), cur_dish['num'], font=f_num_italic, fill=(*cur_dish['accent_color'], alpha_val))
            draw.text((lx + 130, num_y + 20 + dy), "/  08", font=f_num_sub, fill=(245, 235, 220, alpha_val))
            draw.text((lx, 380 + dy), cur_dish['tag'], font=f_tag, fill=(*cur_dish['accent_color'], alpha_val))
            draw.text((lx, 412 + dy), cur_dish['title1'], font=f_playfair_bold, fill=(255, 255, 255, alpha_val))
            draw.text((lx, 478 + dy), cur_dish['title2'], font=f_playfair_italic, fill=(*cur_dish['accent_color'], alpha_val))
            draw.text((lx, 555 + dy), cur_dish['desc'], font=f_desc, fill=(247, 241, 233, alpha_val), spacing=8)
            draw.text((lx, 645 + dy), cur_dish['price'], font=f_price, fill=(255, 255, 255, alpha_val))
            draw.text((lx + 140, 658 + dy), "ON THE MENU  →", font=f_price_sub, fill=(240, 185, 90, alpha_val))
        else:
            sub_t = (trans_t - 0.5) / 0.5
            fade = sub_t
            dy = int((1.0 - sub_t) * 22)
            alpha_val = int(255 * fade)
            
            draw.text((lx, num_y + dy), next_dish['num'], font=f_num_italic, fill=(*next_dish['accent_color'], alpha_val))
            draw.text((lx + 130, num_y + 20 + dy), "/  08", font=f_num_sub, fill=(245, 235, 220, alpha_val))
            draw.text((lx, 380 + dy), next_dish['tag'], font=f_tag, fill=(*next_dish['accent_color'], alpha_val))
            draw.text((lx, 412 + dy), next_dish['title1'], font=f_playfair_bold, fill=(255, 255, 255, alpha_val))
            draw.text((lx, 478 + dy), next_dish['title2'], font=f_playfair_italic, fill=(*next_dish['accent_color'], alpha_val))
            draw.text((lx, 555 + dy), next_dish['desc'], font=f_desc, fill=(247, 241, 233, alpha_val), spacing=8)
            draw.text((lx, 645 + dy), next_dish['price'], font=f_price, fill=(255, 255, 255, alpha_val))
            draw.text((lx + 140, 658 + dy), "ON THE MENU  →", font=f_price_sub, fill=(240, 185, 90, alpha_val))
    else:
        draw.text((lx, num_y), cur_dish['num'], font=f_num_italic, fill=(*cur_dish['accent_color'], 255))
        draw.text((lx + 130, num_y + 20), "/  08", font=f_num_sub, fill=(245, 235, 220, 245))
        draw.text((lx, 380), cur_dish['tag'], font=f_tag, fill=(*cur_dish['accent_color'], 255))
        draw.text((lx, 412), cur_dish['title1'], font=f_playfair_bold, fill=(255, 255, 255, 255))
        draw.text((lx, 478), cur_dish['title2'], font=f_playfair_italic, fill=(*cur_dish['accent_color'], 255))
        draw.text((lx, 555), cur_dish['desc'], font=f_desc, fill=(247, 241, 233, 255), spacing=8)
        draw.text((lx, 645), cur_dish['price'], font=f_price, fill=(255, 255, 255, 255))
        draw.text((lx + 140, 658), "ON THE MENU  →", font=f_price_sub, fill=(240, 185, 90, 255))
        
    # 4C. Right Column (THE TABLE Menu Tracker - Clear, Bold & Highly Legible)
    rx = 1500
    draw.text((rx, 245), "THE TABLE", font=f_menu_title, fill=(235, 195, 145, 255))
    
    menu_base_y = 290
    menu_dy = 46
    
    marker_pos = dish_idx + (trans_t if is_transition else 0)
    current_indicator_y = menu_base_y + int(marker_pos * menu_dy) + 11
    draw.line([rx - 32, current_indicator_y, rx - 10, current_indicator_y], fill=(*cur_dish['accent_color'], 255), width=3)
    
    for i, d in enumerate(DISHES):
        my = menu_base_y + i * menu_dy
        if i == dish_idx:
            if is_transition:
                g_val = int(255 * (1 - trans_t) + 200 * trans_t)
                draw.text((rx, my), d['menu_name'], font=f_menu_active, fill=(g_val, int(g_val*0.78), int(g_val*0.4), 255))
            else:
                draw.text((rx, my), d['menu_name'], font=f_menu_active, fill=(*d['accent_color'], 255))
        elif is_transition and next_dish and i == dish_idx + 1:
            g_val = int(200 * (1 - trans_t) + 255 * trans_t)
            draw.text((rx, my), d['menu_name'], font=f_menu_active, fill=(g_val, int(g_val*0.78), int(g_val*0.4), 255))
        else:
            # High-contrast readable inactive dish names (Bold silver-gold)
            draw.text((rx, my), d['menu_name'], font=f_menu_inactive, fill=(216, 203, 186, 240))
            
    # 4D. Bottom Progress Bar - NO HINDI WORDS
    bx1, bx2 = 95, 1825
    draw.text((bx1, 985), "SCROLL TO SERVE THE NEXT DISH", font=f_small, fill=(216, 203, 186, 240))
    
    bar_start_x = bx1 + 300
    bar_end_x = bx2
    bar_total_w = bar_end_x - bar_start_x
    progress_w = int((frame_idx / float(total_frames - 1)) * bar_total_w)
    
    draw.line([bar_start_x, 994, bar_end_x, 994], fill=(55, 46, 36, 255), width=2)
    if progress_w > 0:
        draw.line([bar_start_x, 994, bar_start_x + progress_w, 994], fill=(*cur_dish['accent_color'], 255), width=2)
        
    pil_final = Image.alpha_composite(pil_bg, ui_overlay)
    return pil_final.convert('RGB')

def run_render():
    TOTAL = TOTAL_FRAMES
    print(f'Starting Exact Reference Native Render: {TOTAL} frames at 1920x1080 (Bigger Hero Scale, Zero Text Overlap, No Hindi Words)...')
    t_start = time.time()
    
    for i in range(TOTAL):
        frame_img = render_exact_frame(i, TOTAL)
        out_webp = os.path.join(FRAMES_DIR, f'frame_{i:03d}.webp')
        frame_img.save(out_webp, 'WEBP', quality=88)
        if (i + 1) % 15 == 0 or i == TOTAL - 1:
            print(f'Rendered frame {i+1}/{TOTAL} ({((i+1)/TOTAL)*100:.1f}%)')
            
    print(f'All {TOTAL} exact frames saved in frames_native/ in {time.time() - t_start:.2f}s!')
    
    # Re-encode MP4 Video via ffmpeg
    mp4_out = os.path.join(WORKSPACE, 'Anjappar_Cinematic_Animation.mp4')
    print(f'Encoding native 1080p 30fps MP4: {mp4_out}...')
    ffmpeg_cmd = [
        'ffmpeg', '-y',
        '-framerate', '30',
        '-i', os.path.join(FRAMES_DIR, 'frame_%03d.webp'),
        '-c:v', 'libx264',
        '-pix_fmt', 'yuv420p',
        '-crf', '18',
        '-preset', 'medium',
        mp4_out
    ]
    subprocess.run(ffmpeg_cmd, check=True)
    print(f'MP4 Video successfully updated: {os.path.getsize(mp4_out)} bytes!')

if __name__ == '__main__':
    run_render()
