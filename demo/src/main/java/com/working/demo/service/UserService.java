package com.working.demo.service;

import com.working.demo.entity.dto.user.UserLoginDTO;
import com.working.demo.entity.dto.user.UserRegisterDTO;
import com.working.demo.entity.vo.PublicVO.LoginVO;
import com.working.demo.entity.vo.user.UserVO;
import org.springframework.stereotype.Service;

public interface UserService {

    LoginVO login(UserLoginDTO loginDTO);

    UserVO register(UserRegisterDTO registerDTO);
}
