from odoo import models, fields, api

class ResPartner(models.Model):
    _inherit = 'res.partner'  # คีย์เวิร์ดสำคัญ! บอกว่าจะไปแก้ model นี้

    # เพิ่ม Column ใหม่เข้าไปใน Table เดิม
    nickname = fields.Char(string='Nick Name')

    # --- ORM OVERRIDE (ส่วน Logic) ---
    
    # ดักจับจังหวะ "Create" (Insert ลง DB)
    @api.model
    def create(self, vals):
        # vals คือ dict ของข้อมูลที่ส่งมา เช่น {'name': 'John', 'email': '...'}
        
        # Logic: ถ้าไม่มี nickname ให้ copy จาก name
        if not vals.get('nickname'):
            vals['nickname'] = vals.get('name')

        # เรียกฟังก์ชัน create ของตัวแม่ (super) เพื่อบันทึกลง DB จริงๆ
        # ถ้าไม่เรียกบรรทัดนี้ ข้อมูลจะไม่ถูก save!
        record = super(ResPartner, self).create(vals)
        
        print(f"--- Created Contact: {record.name} with Nickname: {record.nickname} ---")
        return record

    # ดักจับจังหวะ "Write" (Update DB)
    def write(self, vals):
        # Logic: ถ้ามีการแก้ nickname ให้ print log
        if 'nickname' in vals:
            print(f"--- Changing nickname for {self.name} to {vals['nickname']} ---")
            
        return super(ResPartner, self).write(vals)