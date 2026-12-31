# Logo Design Studio kese use karein?

From the first brief to the 16 px test.

- GitHub repo: https://github.com/antrralpandey/logo-design-studio
- Live demo: https://antrralpandey.github.io/logo-design-studio/

## Method 1: Chat me (sabse easy)

1. **Repo kholo**: https://github.com/antrralpandey/logo-design-studio
2. **Single-file download karo**: repo me `logo-design-studio.md` file kholo, phir **Download raw file** button dabao. Chat ke liye yahi file hai; iske andar pura skill hai, alag se `SKILL.md` dhoondhne ki zaroorat nahi.
3. **AI chat kholo**: apne AI chat (jaise ChatGPT ya Claude) me ek nayi chat shuru karo.
4. **File attach karo**: paperclip / attach button se download ki hui `logo-design-studio.md` file us chat me lagao.
5. **Prompt paste karo**: neeche wala prompt copy karke usi message me paste karo, aur saath me apne brand ka naam aur details bhi likh do.
6. **Concept choose karo**: agent research karke 3 alag concepts dega. Jo pasand aaye, reply me uska naam ya number likh do, jaise "Concept B final karo".
7. **Final check karo**: final logo ko 16 px par, dark aur light background par, aur naam ki spelling ke saath check karo. Phir SVG + transparent PNG files le lo.

### Copy-paste prompt

```text
Use $logo-design-studio.

Act as a senior brand identity designer and creative director.

Research the industry, competitors, target audience and visual identity before designing.

Develop three completely different original logo concepts.

Avoid generic AI aesthetics, stock icons and predictable industry symbols.

Explain the design thinking behind every concept.

Select and refine the strongest concept.

Deliver professional logo variations, typography, colour palette, supporting graphics, SVG, transparent PNG and brand guidelines.
```

> Sirf "logo banao" mat likho. Brand ka exact naam aur logo kahan use hoga, ye 2 cheezein doge to result bahut better aayega.

## Method 2: Coding agent ke liye

1. Apne project folder me terminal kholo. Node.js 22.20 ya usse naya hona chahiye.
2. Ye command chalao:

```bash
npx skills add antrralpandey/logo-design-studio --skill logo-design-studio
```

3. Apne coding agent me upar wala prompt paste karo. File attach karne ki zaroorat nahi, skill install ho chuka hai.

**Manual install:** repo ka `skills/logo-design-studio` pura folder copy karke apne project ke `.agents/skills/logo-design-studio/` me rakho. Subfolders saath me rakho, alag mat karo.

## Aam galtiyaan

- **File attach karna bhool jana**: chat method me file bina prompt adhura hai.
- **Naam ki spelling galat dena**: logo me wahi spelling aayegi jo tum doge.
- **Sirf bada size dekhna**: favicon aur app icon 16 px ke hote hain, wahi asli test hai.
- **Trademark samajh lena**: ye skill design me madad karta hai, trademark clearance alag se check karna padta hai.

---

Logo Design Studio · MIT license · https://github.com/antrralpandey/logo-design-studio
