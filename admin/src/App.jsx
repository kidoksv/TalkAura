import React, { useEffect, useState } from 'react';
import { createRoot } from 'react-dom/client';
import { Button, Card, Form, Input, Layout, Space, Statistic, Table, Typography } from 'antd';
import axios from 'axios';
import 'antd/dist/reset.css';

const api = axios.create({ baseURL: import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api/v1' });

function App() {
  const [token, setToken] = useState(localStorage.getItem('admin_token') || '');
  const [stats, setStats] = useState({});
  const [users, setUsers] = useState([]);

  const load = async () => {
    if (!token) return;
    api.defaults.headers.common.Authorization = `Bearer ${token}`;
    const [statsRes, usersRes] = await Promise.all([api.get('/admin/stats'), api.get('/admin/users')]);
    setStats(statsRes.data);
    setUsers(usersRes.data);
  };

  useEffect(() => { load(); }, [token]);

  return (
    <Layout style={{ minHeight: '100vh', padding: 24 }}>
      <Typography.Title level={2}>AI Translator 管理后台</Typography.Title>
      <Card style={{ marginBottom: 16 }}>
        <Form layout="inline" onFinish={(v) => { localStorage.setItem('admin_token', v.token); setToken(v.token); }}>
          <Form.Item name="token" label="Admin JWT" style={{ flex: 1 }}>
            <Input.Password placeholder="粘贴管理员 JWT" />
          </Form.Item>
          <Button htmlType="submit" type="primary">连接</Button>
        </Form>
      </Card>
      <Space size="large" wrap style={{ marginBottom: 16 }}>
        <Card><Statistic title="用户数" value={stats.users || 0} /></Card>
        <Card><Statistic title="翻译数" value={stats.translations || 0} /></Card>
        <Card><Statistic title="Token 消耗" value={stats.tokens || 0} /></Card>
        <Card><Statistic title="收入(美分)" value={stats.revenue_cents || 0} /></Card>
      </Space>
      <Card title="用户管理">
        <Table rowKey="id" dataSource={users} columns={[
          { title: '邮箱', dataIndex: 'email' },
          { title: '套餐', dataIndex: 'plan' },
          { title: '状态', dataIndex: 'is_active', render: (v) => v ? '正常' : '封禁' },
          { title: '创建时间', dataIndex: 'created_at' }
        ]} />
      </Card>
    </Layout>
  );
}

createRoot(document.getElementById('root')).render(<App />);
