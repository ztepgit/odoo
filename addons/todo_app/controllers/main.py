from odoo import http
from odoo.http import request
import json

class TodoController(http.Controller):

    # Define Route (เหมือน @Get('/api/tasks'))
    @http.route('/api/tasks', type='http', auth='public', methods=['GET'], csrf=False)
    def get_all_tasks(self):
        # 1. Query Data (ใช้ ORM)
        # sudo() คือ bypass security rule (เหมือน admin query) เพื่อให้อ่านได้ชัวร์ๆ
        tasks = request.env['todo.task'].sudo().search([])

        # 2. Format Data (Serialize)
        data = []
        for task in tasks:
            data.append({
                'id': task.id,
                'name': task.name,
                'is_done': task.is_done,
            })

        # 3. Return JSON
        return request.make_response(
            json.dumps(data),
            headers={'Content-Type': 'application/json'}
        )
    # Define Route สำหรับลบ (รับ task_id เข้ามา)
    @http.route('/api/tasks/<int:task_id>', type='http', auth='public', methods=['DELETE'], csrf=False)
    def delete_task(self, task_id):
        # 1. ค้นหา Task ตาม ID ที่ส่งมา
        # limit=1 เพื่อความชัวร์ว่าได้ตัวเดียว
        task = request.env['todo.task'].sudo().search([('id', '=', task_id)], limit=1)
        
        # 2. เช็กว่าเจอไหม?
        if not task:
            return request.make_response(
                json.dumps({'error': 'Task not found'}), 
                headers={'Content-Type': 'application/json'},
                status=404
            )
        
        # 3. ลบ (Unlink) <-- นี่คือคำสั่งลบใน Odoo
        try:
            task.unlink()
        except Exception as e:
            return request.make_response(
                json.dumps({'error': str(e)}),
                headers={'Content-Type': 'application/json'},
                status=400
            )

        # 4. Return Success
        return request.make_response(
            json.dumps({'success': True, 'id': task_id, 'message': 'Deleted successfully'}),
            headers={'Content-Type': 'application/json'}
        )