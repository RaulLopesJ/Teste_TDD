# task_manager.py
class TaskManager:
    def __init__(self):
        self._tasks = {}
        self._next_id = 1

    def add_task(self, name, description):
        if not name or not name.strip():
            raise ValueError("O nome da tarefa não pode ser vazio.")

        task_id = self._next_id
        self._tasks[task_id] = {
            'id': task_id,
            'name': name,
            'description': description,
            'status': 'em andamento'
        }
        self._next_id += 1
        return task_id

    def get_task(self, task_id):
        return self._tasks.get(task_id)

    def _get_task_or_raise_error(self, task_id):
        """Função auxiliar para evitar repetição de código (Refatoração)."""
        task = self.get_task(task_id)
        if not task:
            raise ValueError(f"Tarefa com ID {task_id} não encontrada.")
        return task

    def mark_as_completed(self, task_id):
        task = self._get_task_or_raise_error(task_id)
        if task['status'] != 'concluída':
            task['status'] = 'concluída'
            return True
        return False

    def mark_as_in_progress(self, task_id):
        task = self._get_task_or_raise_error(task_id)
        
        # [cite_start]REGRA ADICIONADA PARA O TEST-06 [cite: 159]
        if task['status'] == 'concluída':
            raise ValueError("Não é possível alterar o status de uma tarefa concluída.")

        if task['status'] != 'em andamento':
            task['status'] = 'em andamento'
            return True
        return False

    def edit_task(self, task_id, new_name, new_description):
        task = self._get_task_or_raise_error(task_id)
        if not new_name or not new_name.strip():
            raise ValueError("O nome da tarefa não pode ser vazio.")
        
        task['name'] = new_name
        task['description'] = new_description
        return True

    def delete_task(self, task_id):
        self._get_task_or_raise_error(task_id) # Apenas verifica se existe
        del self._tasks[task_id]
        return True