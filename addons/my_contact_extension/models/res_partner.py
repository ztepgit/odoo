from odoo import models, fields, api

class ResPartner(models.Model):
    _inherit = 'res.partner'

    nickname = fields.Char(string='Nick Name')

    # --- ส่วนเดิม (Backend Logic) ---
    @api.model
    def create(self, vals):
        if not vals.get('nickname'):
            vals['nickname'] = vals.get('name')
        return super(ResPartner, self).create(vals)

    def write(self, vals):
        # เพิ่ม Logic นี้ใน Write ด้วย ถ้าอยากให้แก้ชื่อแล้ว Nickname แก้ตาม (ถ้า Nickname ยังว่าง)
        if 'name' in vals and not vals.get('nickname'): 
             # เช็กยากนิดนึงใน write เพราะเราไม่รู้ว่า record เดิมมี nickname ไหม 
             # ปกติเราจะไม่ค่อย auto-update ใน write ถ้า user ไม่ได้สั่ง
             pass 
        return super(ResPartner, self).write(vals)

    # --- ส่วนใหม่ (UI Logic - Realtime) ---
    @api.onchange('name')  # เมื่อ field 'name' เปลี่ยนค่าในหน้าจอ
    def _onchange_name(self):
        # self ใน onchange คือข้อมูลบนหน้าจอ (ยังไม่เข้า DB)
        if self.name and not self.nickname:
            self.nickname = self.name