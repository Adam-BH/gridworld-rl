import gymnasium as gym
import numpy as np
import matplotlib.pyplot as plt

def train_agent(env, episodes, alpha, gamma, updateQ):
    q_table = np.zeros((env.observation_space.n, env.action_space.n))
    rewardPerEpisode = np.zeros(episodes)
    
    for episode in range(episodes):
        state, _ = env.reset()
        terminated = False
        
        while not terminated:
            action = env.action_space.sample()
            next_state, reward, terminated, _, _ = env.step(action)
            q_table = updateQ(q_table, state, action, reward, next_state, alpha, gamma)
            
            rewardPerEpisode[episode] += reward
            
            state = next_state
            
    env.close()
    return q_table, rewardPerEpisode

def extract_policy(env, q_table):
    policy = {state: np.argmax(q_table[state]) for state in range(env.observation_space.n)}
    return policy

def render_policy(env, policy):
    state, _ = env.reset()
    terminated = False
    
    while not terminated:
        env.render()
        action = policy[state]
        state, _, terminated, _, _ = env.step(action)
    

def update_q_sarsa(q_table, state, action, reward, next_state, alpha, gamma):
    next_action = np.argmax(q_table[next_state])
    td_target = reward + gamma * q_table[next_state][next_action]
    td_delta = td_target - q_table[state][action]
    q_table[state][action] += alpha * td_delta
    return q_table
  
def update_q_qlearning(q_table, state, action, reward, next_state, alpha, gamma):
    td_target = reward + gamma * np.max(q_table[next_state])
    td_delta = td_target - q_table[state][action]
    q_table[state][action] += alpha * td_delta
    return q_table

if __name__ == '__main__':
    trainEnv = gym.make('FrozenLake-v1', map_name="8x8", render_mode=None, is_slippery=False)
    testEnv = gym.make('FrozenLake-v1', map_name="8x8", render_mode="human", is_slippery=False)
    train_episodes = 10000
    
    gamma = 0.9
    alpha = 0.9
    
    #train the agent
    Qsarsa, rewardsSarsa = train_agent(trainEnv, train_episodes, alpha, gamma, update_q_sarsa)
    Qqlearning, rewardsQlearning = train_agent(trainEnv, train_episodes, alpha, gamma, update_q_qlearning)
    
    plt.plot(rewardsSarsa, label='SARSA')
    plt.plot(rewardsQlearning, label='Q-Learning')
    plt.xlabel('Episodes')
    plt.ylabel('Total Reward')
    plt.legend()
    plt.show()
    
    #extract the policy
    policySarsa = extract_policy(trainEnv, Qsarsa)
    print("Learned Policy (SARSA):", policySarsa)
    
    policyQlearning = extract_policy(trainEnv, Qqlearning)
    print("Learned Policy (Q-Learning):", policyQlearning)
    
    #render the policy
    render_policy(testEnv, policySarsa)
    render_policy(testEnv, policyQlearning)