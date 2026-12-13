# ต้นฉบับบทที่ 13 ไฟฟ้าสถิต

```
parts/*.part   เนื้อหาแต่ละองค์ประกอบ (<SLIDES> <FULL> <STATE> <SCRIPT>)
figs.py        รูปลายเส้น SVG (คำนวณพิกัดจริง) แทรกด้วย <!--FIG:key-->
eqs.json       สมการ LaTeX แทรกด้วย <!--EQ:key--> / <!--IEQ:key--> (render.mjs → SVG ออฟไลน์)
build.py       build ทุก part แล้วรวมเป็น CH13-Electrostatics.html (shell เดียวกับบทเสียง)
```

ใช้: `npm install mathjax-full` แล้ว `python3 build.py` จากนั้นคัดลอก `CH13-Electrostatics.html` ไปทับ `ch13-electrostatics/index.html`
เพิ่มหัวข้อใหม่: สร้าง `parts/<name>.part` แล้วเพิ่มชื่อใน `CHAPTER`, `PLABEL`, `KIND` ของ `build.py`
